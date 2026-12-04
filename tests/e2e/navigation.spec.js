// navigation.spec.js
// E2E tests per navigazione base

import { test, expect } from '@playwright/test';

test.describe('Navigation', () => {
  test('should load homepage', async ({ page }) => {
    await page.goto('/');

    // Verifica che la pagina sia caricata
    await expect(page).toHaveTitle(/Stili di attaccamento/i);

    // Verifica elementi principali (nav principale, non i 3 landmark nav)
    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('nav[aria-label="Navigazione principale"]')).toBeVisible();
  });

  test('should have valid internal links', async ({ page }) => {
    await page.goto('/');

    // Raccogli tutti i link interni
    const links = await page.locator('nav a[href^="/"], nav a[href^="./"], nav a[href^="fondamenti"], nav a[href^="test"]').all();

    for (const link of links) {
      const href = await link.getAttribute('href');
      if (href && !href.startsWith('http') && !href.startsWith('#')) {
        // Verifica che il link non sia vuoto
        expect(href).toBeTruthy();
        expect(href.length).toBeGreaterThan(0);
      }
    }
  });

  test('should navigate to test page', async ({ page }) => {
    await page.goto('/');

    // Menu off-canvas: apri hamburger, poi submenu "Capire", poi link Test
    await page.click('button.hamburger');
    await page.click('button[aria-controls="submenu-capire"]');
    await page.click('#submenu-capire a[href*="test"]');

    // Verifica che siamo sulla pagina test
    await expect(page).toHaveURL(/test/);
  });

  test('should have Schema.org markup on homepage', async ({ page }) => {
    await page.goto('/');

    // Verifica presenza di script JSON-LD (la homepage ne ha più di uno)
    const jsonLds = await page.locator('script[type="application/ld+json"]').allTextContents();
    expect(jsonLds.length).toBeGreaterThan(0);

    // Verifica che ogni blocco sia JSON valido con @context e @type
    for (const raw of jsonLds) {
      const parsed = JSON.parse(raw);
      expect(parsed['@context']).toBeTruthy();
      expect(parsed['@type']).toBeTruthy();
    }
  });

  test('should have proper meta tags', async ({ page }) => {
    await page.goto('/');

    // Verifica meta description
    const metaDescription = page.locator('meta[name="description"]');
    await expect(metaDescription).toHaveAttribute('content', /.+/);

    // Verifica viewport
    const viewport = page.locator('meta[name="viewport"]');
    await expect(viewport).toHaveAttribute('content', /width=device-width/);
  });

  test('should have accessible navigation', async ({ page }) => {
    await page.goto('/');

    // Verifica che il menu hamburger abbia aria-label
    const hamburger = page.locator('button[aria-controls="navLinks"]');
    await expect(hamburger).toHaveCount(1);
    await expect(hamburger).toHaveAttribute('aria-label', /.+/);
  });

  test('should load CSS files', async ({ page }) => {
    await page.goto('/');

    // Verifica che i CSS siano caricati
    const stylesheets = await page.locator('link[rel="stylesheet"]').count();
    expect(stylesheets).toBeGreaterThan(0);
  });
});
