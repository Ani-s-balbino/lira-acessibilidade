import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const server = fileURLToPath(new URL('../plugins/completa/scripts/lira-mcp.mjs', import.meta.url));
function run(...requests) {
  const input = requests.map(r => typeof r === 'string' ? r : JSON.stringify(r)).join('\n') + '\n';
  const proc = spawnSync(process.execPath, [server], { input, encoding: 'utf8', timeout: 5000 });
  assert.equal(proc.status, 0, proc.stderr);
  assert.equal(proc.stderr, '');
  return proc.stdout.trim().split('\n').map(line => JSON.parse(line));
}
const request = (id, method, params = {}) => ({ jsonrpc: '2.0', id, method, params });
const init = request(0, 'initialize', {
  protocolVersion: '2025-11-25', capabilities: {}, clientInfo: { name: 'testes', version: '1' }
});
const qa = 'lira_revisar_qa';
const html = 'lira_relatorio_html';
const caso = { titulo: 'Foco', passos: 'Pressionar Tab', esperado: 'Foco no botão', status: 'reprovado' };
const sample = { titulo: 'Página inicial', ambiente: 'Laboratório', limites: 'Apenas teclado', casos: [caso] };
const call = (id, name, args) => request(id, 'tools/call', { name, arguments: args });

test('Inicialização, notificação sem resposta, inventário e revisão de lacunas', () => {
  const [start, list, review] = run(init, request(undefined, 'notifications/initialized'),
    request(1, 'tools/list'), call('qa', qa, sample));
  assert.equal(start.result.protocolVersion, '2025-11-25');
  assert.equal(start.result.serverInfo.version, readFileSync(new URL('../VERSION',import.meta.url),'utf8').trim());
  assert.deepEqual(list.result.tools.map(t => t.name), [qa, html]);
  assert.equal(review.id, 'qa');
  assert.match(review.result.content[0].text, /evidência.+impacto.+reteste/);
});

test('Descoberta e chamada independentes com metadados por requisição', () => {
  const _meta = { 'io.modelcontextprotocol/protocolVersion': '2026-07-28', 'io.modelcontextprotocol/clientCapabilities': {} };
  const [discovery, report, unsupported, malformed] = run(request(0, 'server/discover', { _meta }),
    request(1, 'tools/call', { _meta, name: html, arguments: sample }),
    request(2, 'tools/list', { _meta: { ..._meta, 'io.modelcontextprotocol/protocolVersion': 'inválida' } }),
    request(3, 'tools/list'));
  assert.ok(discovery.result.supportedVersions.includes('2026-07-28'));
  assert.equal(report.result.resultType, 'complete');
  assert.equal(report.result.isError, false);
  assert.equal(unsupported.error.code, -32022);
  assert.equal(malformed.error.code, -32602);
});

test('Relatório com texto literal, idioma, índice, limites e casos pendentes', () => {
  const payload = '</title><script>alert(1)</script>&';
  const [, result] = run(init, call(1, html, {
    ...sample, titulo: payload, casos: [{ ...caso, titulo: payload, status: 'não executado' }, caso]
  }));
  const page = result.result.content[0].text;
  assert.doesNotMatch(page, /<script/i);
  assert.match(page, /&lt;script&gt;alert\(1\)&lt;\/script&gt;&amp;/);
  assert.match(page, /lang="pt-BR"/);
  assert.match(page, /Apenas teclado/);
  assert.match(page, /Execução pendente/);
  for (const [, target] of page.matchAll(/href="#([^"]+)"/g)) assert.ok(page.includes('id="' + target + '"'));
});

test('Trata erros de protocolo, protege os campos e continua respondendo', () => {
  const [parse, , method, tool, ...rest] = run('{', init, request(1, 'xyz'), call(2, 'xyz', sample),
    ...[{ casos: [] }, { titulo: ' ' }, { casos: [{ ...caso, status: 'talvez' }] },
      { campo: 'extra' }, { casos: Array(51).fill(caso) }, { limites: 'x'.repeat(2001) }]
      .map((patch, i) => call(i + 3, html, { ...sample, ...patch })), request(9, 'ping'));
  assert.deepEqual([parse, method, tool].map(r => r.error.code), [-32700, -32601, -32602]);
  assert.deepEqual(rest.pop().result, {});
  assert.equal(rest.length, 6);
  for (const r of rest) assert.equal(r.result.isError, true);
});
