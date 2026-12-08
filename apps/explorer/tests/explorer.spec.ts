import { test, expect } from "@playwright/test";

test("consulta real de carreras, ficha y fuentes", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Explora la oferta académica" })).toBeVisible();
  await page.getByLabel("Carrera o institución").fill("software");
  await page.getByRole("button", { name: "Buscar", exact: true }).click();
  await expect(page.getByRole("status")).toContainText("registros de oferta");
  await page.getByRole("button", { name: /Ver ficha de/ }).first().click();
  await expect(page.getByRole("region", { name: "Ficha de oferta" })).toBeVisible();
  await expect(page.getByText("No hay datos validados de salario", { exact: false })).toBeVisible();
  await page.getByRole("button", { name: "Cerrar ficha" }).click();
  await page.getByRole("link", { name: "Trabajo y evolución" }).click();
  await expect(page.getByRole("heading", { name: "Contexto laboral nacional" })).toBeVisible();
  await expect(page.getByRole("table")).toBeVisible();
  await page.getByLabel("Indicador", { exact: true }).selectOption("average_wage");
  await expect(page.getByRole("heading", { name: "Salario promedio por plaza" })).toBeVisible();
  await page.getByRole("link", { name: "Fuentes", exact: true }).click();
  await expect(page.getByRole("heading", { name: "Fuentes y cobertura" })).toBeVisible();
  await expect(page.getByText("Validada para uso local", { exact: true })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy();
});

test("filtro territorial, paginación y búsqueda sin resultados", async ({ page }) => {
  await page.goto("/");
  await page.getByLabel("Provincia", { exact: true }).selectOption("MANABÍ");
  await expect(page.getByRole("table")).toContainText("MANABÍ");
  await page.getByRole("button", { name: "Siguiente", exact: true }).click();
  await expect(page.getByText(/^21–40 de/)).toBeVisible();
  await page.getByLabel("Carrera o institución").fill("zzzinexistentezz");
  await page.getByRole("button", { name: "Buscar", exact: true }).click();
  await expect(page.getByText("No hay coincidencias.", { exact: false })).toBeVisible();
});
