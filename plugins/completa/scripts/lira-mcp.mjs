#!/usr/bin/env node
import { createInterface } from 'node:readline';

// MCP stdio. Cada linha é uma mensagem JSON-RPC. Nenhum dado é persistido.
const info = { name: 'lira-acessibilidade', version: '3.1.1' };
const modern = '2026-07-28';
const legacy = ['2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05'];
const versions = [modern, ...legacy];
const prefix = 'io.modelcontextprotocol/';
const capabilities = { tools: {} };
const states = ['aprovado', 'reprovado', 'bloqueado', 'não executado'];
const labels = {
  titulo: 'Título', passos: 'Passos', esperado: 'Resultado esperado', status: 'Situação',
  obtido: 'Resultado obtido', evidencia: 'Evidência', impacto: 'Impacto', reteste: 'Reteste',
  metodo: 'Método e tecnologia assistiva', severidade: 'Severidade'
};
const field = { type: 'string', minLength: 1, maxLength: 2000, pattern: '\\S' };
const properties = Object.fromEntries(Object.keys(labels).map(key => [key, field]));
properties.status = { type: 'string', enum: states };
const item = {
  type: 'object', additionalProperties: false, properties,
  required: ['titulo', 'passos', 'esperado', 'status']
};
const inputSchema = {
  type: 'object', additionalProperties: false,
  required: ['titulo', 'ambiente', 'limites', 'casos'],
  properties: {
    titulo: field, ambiente: field, limites: field,
    casos: { type: 'array', minItems: 1, maxItems: 50, items: item }
  }
};
const tools = [
  ['lira_revisar_qa', 'Resume os casos informados e aponta lacunas nas evidências. Use dados sem informações pessoais.'],
  ['lira_relatorio_html', 'Devolve o relatório HTML dos casos fornecidos, sem salvar arquivos. Use dados sem informações pessoais.']
].map(([name, description]) => ({
  name, description, inputSchema,
  annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false }
}));

function object(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}

// Valida apenas o subconjunto de JSON Schema empregado pelas duas ferramentas.
function validate(value, schema = inputSchema, path = 'dados') {
  if (schema.type === 'array') {
    if (!Array.isArray(value) || value.length < schema.minItems || value.length > schema.maxItems)
      throw new Error(path + ' deve conter de 1 a 50 casos.');
    value.forEach((v, i) => validate(v, schema.items, path + '[' + i + ']'));
  } else if (schema.type === 'object') {
    if (!object(value) || Object.keys(value).some(k => !Object.hasOwn(schema.properties, k)))
      throw new Error(path + ' deve ser um objeto apenas com os campos previstos.');
    for (const k of schema.required)
      if (!Object.hasOwn(value, k)) throw new Error('Falta o campo ' + path + '.' + k + '.');
    for (const [k, v] of Object.entries(value)) validate(v, schema.properties[k], path + '.' + k);
  } else if (schema.enum) {
    if (!schema.enum.includes(value)) throw new Error(path + ' deve usar uma situação prevista no esquema.');
  } else if (typeof value !== 'string' || !value.trim() || [...value].length > schema.maxLength) {
    throw new Error(path + ' deve conter texto com até 2.000 caracteres.');
  }
}

function gaps(c) {
  const needed = {
    aprovado: ['obtido', 'evidencia', 'metodo'],
    reprovado: ['obtido', 'evidencia', 'metodo', 'impacto', 'severidade', 'reteste'],
    bloqueado: ['obtido', 'reteste'],
    'não executado': []
  }[c.status];
  const missing = needed.filter(k => !c[k]).map(k => labels[k].toLowerCase());
  if (missing.length) return 'Faltam dados para a análise. Confira ' + missing.join(', ') + '.';
  if (c.status === 'não executado') return 'Execução pendente.';
  if (c.status === 'bloqueado') return 'Resolva o impedimento antes de repetir o teste.';
  return 'Campos previstos preenchidos. A evidência ainda requer análise.';
}

function summary(cases) {
  return states.map(s => cases.filter(c => c.status === s).length + ' com situação “' + s + '”').join(', ') + '.';
}
const note = 'As situações foram informadas por quem preparou o relatório. A Lira apenas organizou os dados. A análise de conformidade exige avaliação própria.';
function escape(s) {
  return s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
}

function render({ titulo, ambiente, limites, casos }) {
  const sections = casos.map((c, i) => {
    const terms = Object.keys(labels).filter(k => k !== 'titulo' && c[k])
      .map(k => '<dt>' + labels[k] + '</dt><dd>' + escape(c[k]) + '</dd>').join('\n');
    return `<section><h2 id="caso-${i + 1}">${i + 1}. ${escape(c.titulo)}</h2>
<dl>${terms}</dl><p>${gaps(c)}</p><a href="#indice">Voltar ao índice</a></section>`;
  });
  return `<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Relatório de QA | ${escape(titulo)}</title>
<style>
body{font:1.125rem/1.6 system-ui,sans-serif;margin:auto;max-width:68ch;padding:1rem;color:#182636;background:white;overflow-wrap:anywhere}
h1,h2{line-height:1.25}dt{font-weight:bold;margin-top:1em}dd{margin:0;white-space:pre-wrap}
a{color:#164993}a:focus-visible{outline:3px solid #8c2c07;outline-offset:3px}
section{border-top:1px solid #567;margin-top:2em}
</style></head><body><main>
<h1>${escape(titulo)}</h1><p>${note}</p>
<dl><dt>Ambiente</dt><dd>${escape(ambiente)}</dd><dt>Limites</dt><dd>${escape(limites)}</dd></dl>
<p>${summary(casos)}</p><nav aria-labelledby="indice"><h2 id="indice">Índice dos casos</h2>
<ol>${casos.map((c, i) => `<li><a href="#caso-${i + 1}">${escape(c.titulo)} (${c.status})</a></li>`).join('')}</ol>
</nav>${sections.join('\n')}</main></body></html>`;
}

function call({ name, arguments: args }) {
  try {
    validate(args);
  } catch (error) {
    return { isError: true, content: [{ type: 'text', text: error.message }] };
  }
  const text = name === 'lira_relatorio_html' ? render(args)
    : [note, summary(args.casos), ...args.casos.map((c, i) => 'Caso ' + (i + 1) + '. ' + gaps(c))].join('\n');
  return { content: [{ type: 'text', text }], isError: false };
}

let initialized = false;
function dispatch(request) {
  const { id, method, params = {} } = request ?? {};
  const rpcError = (code, message, data) => ({ error: { code, message, data } });
  if (!object(request) || request.jsonrpc !== '2.0' || typeof method !== 'string')
    return { id: null, ...rpcError(-32600, 'Requisição inválida.') };
  if (id === undefined) return;
  if (typeof id !== 'string' && !Number.isSafeInteger(id))
    return { id: null, ...rpcError(-32600, 'Identificador inválido.') };
  const fail = (...args) => ({ id, ...rpcError(...args) });
  if (!object(params)) return fail(-32602, 'Parâmetros inválidos.');
  if (method === 'initialize') {
    const version = params.protocolVersion;
    if (typeof version !== 'string') return fail(-32602, 'Informe a versão do protocolo.');
    initialized = true;
    return { id, result: { protocolVersion: legacy.includes(version) ? version : legacy[0], capabilities, serverInfo: info } };
  }
  const meta = params._meta;
  const version = meta?.[prefix + 'protocolVersion'];
  const current = version !== undefined || !initialized;
  if (current) {
    if (typeof version !== 'string' || !object(meta?.[prefix + 'clientCapabilities']))
      return fail(-32602, 'Informe a versão e as capacidades em _meta ou inicie uma sessão com initialize.');
    if (version !== modern)
      return fail(-32022, 'Versão incompatível.', { requested: version, supported: versions });
  }
  const ok = result => ({ id, result: current
    ? { ...result, resultType: 'complete', _meta: { [prefix + 'serverInfo']: info } } : result });
  switch (method) {
    case 'server/discover':
      return ok({ supportedVersions: versions, capabilities, ttlMs: 0, cacheScope: 'private' });
    case 'ping': return ok({});
    case 'tools/list': return ok({ tools });
    case 'tools/call':
      if (!tools.some(t => t.name === params.name)) return fail(-32602, 'Ferramenta desconhecida.');
      return ok(call(params));
    default: return fail(-32601, 'Método desconhecido.');
  }
}

for await (const line of createInterface({ input: process.stdin, crlfDelay: Infinity })) {
  let response;
  try {
    response = dispatch(JSON.parse(line));
  } catch (error) {
    const parse = error instanceof SyntaxError;
    response = { id: null, error: { code: parse ? -32700 : -32603, message: parse ? 'JSON inválido.' : 'Erro interno.' } };
  }
  if (response) process.stdout.write(JSON.stringify({ jsonrpc: '2.0', ...response }) + '\n');
}
