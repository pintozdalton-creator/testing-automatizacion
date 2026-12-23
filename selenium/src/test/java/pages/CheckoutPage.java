package pages;

import base.DriverFactory;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object del flujo de datos de envío y confirmación de pedido. */
public class CheckoutPage {

  private final WebDriver driver;
  private final By nombre = By.id("first-name");
  private final By apellido = By.id("last-name");
  private final By postal = By.id("postal-code");
  private final By continuar = By.id("continue");
  private final By finalizar = By.id("finish");
  private final By mensaje = By.className("complete-header");

  public CheckoutPage(WebDriver driver) {
    this.driver = driver;
  }

  private WebDriverWait espera() {
    return new WebDriverWait(driver, Duration.ofSeconds(10));
  }

  public CheckoutPage completarDatos(String n, String a, String p) {
    espera().until(ExpectedConditions.visibilityOfElementLocated(nombre)).sendKeys(n);
    espera().until(ExpectedConditions.visibilityOfElementLocated(apellido)).sendKeys(a);
    espera().until(ExpectedConditions.visibilityOfElementLocated(postal)).sendKeys(p);
    espera().until(ExpectedConditions.elementToBeClickable(continuar));
    try {
      ((org.openqa.selenium.JavascriptExecutor) driver)
          .executeScript("var f=document.querySelector(\"form[action*='resumen']\"); if(f){HTMLFormElement.prototype.submit.call(f);} else {document.getElementById('continue').click();}");
    } catch (Exception e) {
      espera().until(ExpectedConditions.elementToBeClickable(continuar)).click();
    }
    // Si la navegación no ocurrió (race en headless), reintentar una vez.
    try {
      new WebDriverWait(driver, Duration.ofSeconds(5)).until(ExpectedConditions.or(
          ExpectedConditions.urlContains("/checkout/resumen"),
          ExpectedConditions.visibilityOfElementLocated(finalizar),
          ExpectedConditions.textToBePresentInElementLocated(By.tagName("body"), "Resumen del pedido")));
    } catch (Exception primera) {
      if (driver.getCurrentUrl().contains("/checkout") && !driver.getCurrentUrl().contains("resumen")) {
        try {
          ((org.openqa.selenium.JavascriptExecutor) driver)
              .executeScript("document.getElementById('continue').click();");
        } catch (Exception ignored) {
          // sin acción: la espera siguiente reportará el estado real
        }
      }
    }
    new WebDriverWait(driver, Duration.ofSeconds(15)).until(ExpectedConditions.or(
        ExpectedConditions.urlContains("/checkout/resumen"),
        ExpectedConditions.visibilityOfElementLocated(finalizar),
        ExpectedConditions.textToBePresentInElementLocated(By.tagName("body"), "Resumen del pedido")));
    DriverFactory.esperarCarga(driver);
    return this;
  }

  public CheckoutPage finalizar() {
    espera().until(ExpectedConditions.presenceOfElementLocated(finalizar));
    espera().until(ExpectedConditions.elementToBeClickable(finalizar));
    // Enviar el formulario de forma determinista (evita clics perdidos en headless).
    try {
      ((org.openqa.selenium.JavascriptExecutor) driver)
          .executeScript("var f=document.querySelector(\"form[action*='finalizar']\"); if(f){f.requestSubmit?f.requestSubmit():f.submit();} else {document.getElementById('finish').click();}");
    } catch (Exception e) {
      espera().until(ExpectedConditions.elementToBeClickable(finalizar)).click();
    }
    new WebDriverWait(driver, Duration.ofSeconds(15)).until(ExpectedConditions.or(
        ExpectedConditions.visibilityOfElementLocated(mensaje),
        ExpectedConditions.urlContains("/checkout/finalizar")));
    DriverFactory.esperarCarga(driver);
    if (driver.findElements(mensaje).isEmpty()) {
      // Reintento si la navegación no se completó.
      ((org.openqa.selenium.JavascriptExecutor) driver)
          .executeScript("var f=document.querySelector(\"form[action*='finalizar']\"); if(f){f.requestSubmit?f.requestSubmit():f.submit();}");
      DriverFactory.esperarCarga(driver);
    }
    new WebDriverWait(driver, Duration.ofSeconds(15))
        .until(ExpectedConditions.visibilityOfElementLocated(mensaje));
    return this;
  }

  public String getMensaje() {
    return espera().until(ExpectedConditions.visibilityOfElementLocated(mensaje)).getText();
  }
}
