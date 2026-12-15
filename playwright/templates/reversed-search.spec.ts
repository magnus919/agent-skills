// Copy to an isolated Playwright Test project. No live service required.
import { test, expect } from '@playwright/test';

test('a late reply cannot replace the current result', async ({ browser }) => {
  const context = await browser.newContext({ serviceWorkers: 'block' });
  const page = await context.newPage();
  const root = 'https://fixture.invalid/';
  const defective = process.env.STALE_FIXTURE === '1';
  let release!: () => void;
  const gate = new Promise<void>(resolve => { release = resolve; });
  try {
    await context.route('**/*', async route => {
      const url = route.request().url();
      if (url === root) {
        return route.fulfill({ contentType: 'text/html', body: `
          <button>A</button><button>B</button>
          <p id="query"></p><output></output>
          <script>
            const out = document.querySelector('output');
            const current = document.querySelector('#query');
            for (const button of document.querySelectorAll('button')) {
              button.onclick = async () => {
                const key = button.textContent;
                current.textContent = key;
                const value = await (await fetch('/search/' + key)).text();
                if (${defective} || current.textContent === key) out.textContent = value;
                out.dataset.handled = key;
              };
            }
          </script>` });
      }
      if (url === root + 'search/A') {
        await gate;
        return route.fulfill({ body: 'apple' });
      }
      if (url === root + 'search/B') return route.fulfill({ body: 'banana' });
      return route.abort();
    });
    await page.goto(root);
    const pending = page.waitForRequest(root + 'search/A');
    await page.getByRole('button', { name: 'A' }).click();
    await pending;
    await page.getByRole('button', { name: 'B' }).click();
    const result = page.locator('output');
    await expect(result).toHaveText('banana');
    release();
    // Wait for the handler, since the network response can precede rendering.
    await expect(result).toHaveAttribute('data-handled', 'A');
    await expect(page.locator('#query')).toHaveText('B');
    expect(await result.innerText()).toBe('banana');
  } finally {
    release();
    await context.close();
  }
});
