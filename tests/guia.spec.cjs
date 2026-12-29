const { test, expect } = require('@playwright/test');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');

const guia = pathToFileURL(resolve(__dirname, '../docs/lira-em-conjunto.html')).href;

test('Índice, títulos e destinos internos do guia', async ({ page }) => {
  await page.goto(guia);
  await expect(page.locator('html')).toHaveAttribute('lang', 'pt-BR');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(await page.title());
  const indice = page.getByRole('navigation', { name: 'Neste guia' });
  await expect(indice.getByRole('link').first()).toBeVisible();
  const destinos = await page.locator('a[href^="#"]').evaluateAll(links =>
    links.map(link => link.hash.slice(1)));
  for (const id of new Set(destinos)) {
    await expect(page.locator('[id="' + id + '"]')).toHaveCount(1);
  }
  await indice.getByRole('link', { name: /Experimentar um cadastro/ }).press('Enter');
  await expect(page).toHaveURL(/#experimento$/);
  await page.getByRole('link', { name: 'Ir ao campo E-mail' }).press('Enter');
  await expect(page.getByLabel('E-mail', {exact:true})).toBeFocused();
});

for (const width of [320, 1280]) {
  test('Cadastro fictício pelo teclado com largura de ' + width + ' px', async ({ page }) => {
    const falhas = [];
    page.on('pageerror', error => falhas.push(error.message));
    page.on('request', req => {
      if (/^https?:/.test(req.url())) falhas.push(req.url());
    });
    await page.setViewportSize({ width, height: 800 });
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto(guia);
    const campo = page.getByRole('textbox', { name: 'E-mail' });
    const botao = page.getByRole('button', { name: 'Simular cadastro' });
    const status = page.getByRole('status');
    const semRolagemHorizontal = async () => {
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
    };
    await semRolagemHorizontal();
    await expect(botao).toHaveCSS('transition-duration', '0s');
    await expect(status).toBeEmpty();
    await campo.focus();
    await page.keyboard.press('Tab');
    await expect(botao).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(campo).toBeFocused();
    await expect(campo).toHaveAttribute('aria-invalid', 'true');
    await expect(campo).toHaveAccessibleDescription(/Preencha o campo E-mail/);
    await campo.fill('pessoa');
    await expect(status).toBeEmpty();
    await page.keyboard.press('Enter');
    await expect(campo).toHaveValue('pessoa');
    await expect(campo).toHaveAccessibleDescription(/Confira o formato/);
    await expect(status).toContainText('Confira o formato');
    await expect(page.getByText(/^Confira o formato/)).toHaveCount(1);
    await expect(campo).toBeFocused();
    await semRolagemHorizontal();
    await page.keyboard.press('End');
    await page.keyboard.insertText('@example.org');
    await expect(campo).toHaveValue('pessoa@example.org');
    await expect(campo).not.toHaveAttribute('aria-invalid', 'true');
    await expect(campo).toHaveAccessibleDescription(/^Campo obrigatório/);
    await expect(status).toBeEmpty();
    await page.keyboard.press('Tab');
    await page.keyboard.press('Enter');
    await expect(botao).toBeFocused();
    await expect(status).toHaveText('Simulação concluída. Nenhum cadastro foi criado.');
    await semRolagemHorizontal();
    await expect(page).toHaveURL(guia);
    expect(falhas).toEqual([]);
  });
}

test('Relatório gerado pelo MCP com texto literal e navegação de ida e volta', async ({page}) => {
  const { spawnSync } = require('node:child_process');
  const servidor = resolve(__dirname, '../plugins/completa/scripts/lira-mcp.mjs');
  const caso = {titulo:'Foco <img src=x>', passos:'Tab', esperado:'Ação disponível',status:'não executado'};
  const dados = {titulo:'Reteste',ambiente:'Exemplo',limites:'Sem NVDA',casos:[caso]};
  const input = [
    {id:1,method:'initialize',params:{protocolVersion:'2025-11-25',capabilities:{},clientInfo:{name:'teste',version:'1'}}},
    {method:'notifications/initialized'},
    {id:2,method:'tools/call',params:{name:'lira_relatorio_html',arguments:dados}}
  ].map(r=>JSON.stringify({jsonrpc:'2.0',...r})).join('\n')+'\n';
  const run = spawnSync(process.execPath,[servidor],{encoding:'utf8',input,timeout:8000});
  expect(run.status).toBe(0);
  const html = JSON.parse(run.stdout.trim().split('\n').at(-1)).result.content[0].text;
  await page.setViewportSize({width:320,height:680});
  await page.setContent(html);
  await expect(page.locator('img')).toHaveCount(0);
  await expect(page.getByRole('heading',{level:1})).toHaveText('Reteste');
  await page.getByRole('link',{name:/Foco/}).press('Enter');
  await expect(page).toHaveURL(/#caso-1$/);
  await expect(page.getByText('Execução pendente.')).toBeVisible();
  await page.getByRole('link',{name:'Voltar ao índice'}).press('Enter');
  await expect(page).toHaveURL(/#indice$/);
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBeTruthy();
});
