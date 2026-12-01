# Spring Boot 02 — Your First Spring Boot 4 App (Tapri Cloud API)

## 1. Problem Context

With `pom.xml` configured for **Java 25** and **Spring Boot 4.1.3**, it is time to expose Tapri Cloud's live HTTP API on port `8081` so station kiosks and mobile clients can query the tea menu.

Right now `TapriApplication` fails to start a web server because it is missing its entry-point configuration, and `MenuController` has unmapped stub methods.

---

## 2. Concise Concept Lesson

### `@RestController` and `@GetMapping`
- `@RestController` combines `@Controller` + `@ResponseBody`, telling Spring MVC to write method return values directly to the HTTP response body:
  - Returning a `String` produces `text/plain` text (e.g., `pong`, not `"pong"`).
  - Returning a Java `record` or `List<MenuItem>` automatically serializes to JSON via Jackson 3 (`spring-boot-starter-webmvc`).
- `@GetMapping("/path")` binds HTTP `GET` requests to a handler method.

### Path Variables & Query Parameters
- `@PathVariable` extracts a segment from the URL path:
  ```java
  @GetMapping("/hello/{station}")
  public String hello(@PathVariable String station) { ... }
  ```
- `@RequestParam` binds a query parameter (`?price=30`). By default, `@RequestParam` is required (`required = true`), so Spring MVC automatically returns **HTTP 400 Bad Request** if the parameter is missing or cannot be converted to `int`.

### Running Locally on Port `8081`
`src/main/resources/application.properties` sets `server.port=8081`. Launch the app offline anytime with:

```powershell
.\cli\run-app.cmd spring-boot/02-first-spring-boot-app
```

---

## 3. Your Turn

Edit `tracks/spring-boot/02-first-spring-boot-app/workspace/src/main/java/com/tapri/MenuController.java` and `TapriApplication.java`, then verify with `.\cli\lab.cmd check spring-boot/02-first-spring-boot-app`.

### Task 1 — Health Check (`GET /ping`)
Annotate `MenuController` with `@RestController` and map `ping()` to `GET /ping` returning plain text `"pong"` with HTTP 200.

### Task 2 — Full Menu (`GET /menu`)
Map `getMenu()` to `GET /menu` returning all 4 `MenuItem` records from `MENU` as a JSON array in exact order:
`Masala chai (40)`, `Ginger tea (30)`, `Cutting chai (20)`, `Parle-G (10)`.

### Task 3 — Station Greeting (`GET /hello/{station}`)
Map `helloStation(...)` to `GET /hello/{station}` using `@PathVariable` and return plain text:
```text
Welcome to Tapri Cloud, <station>
```
Must work for any station code (e.g., `NDLS`, `BPL`).

### Task 4 — Price Filter (`GET /menu/under?price=N`)
Map `menuUnderPrice(...)` to `GET /menu/under` using `@RequestParam` for `price` and return a JSON array of items **strictly cheaper** than `price` (`item.price() < price`, NOT `<=`), preserving menu order. Missing or non-integer `price` must return HTTP 400.

---

## 4. Interview Defense

### Task 5 — `@SpringBootApplication` Meta-Annotations + `answer.txt`
1. Annotate `TapriApplication` so configuration, auto-configuration, and component scanning are active (and `.\cli\run-app.cmd spring-boot/02-first-spring-boot-app` boots on `http://localhost:8081`).
2. In `workspace/answer.txt`, explain the three annotations combined by `@SpringBootApplication`:
   - `@SpringBootConfiguration`
   - `@EnableAutoConfiguration`
   - `@ComponentScan`

---

## Official References
- Developing Your First Spring Boot Application (Spring Boot 4.1): https://docs.spring.io/spring-boot/4.1/tutorial/first-application/index.html
- Servlet Web Applications & Spring MVC (Spring Boot 4.1): https://docs.spring.io/spring-boot/4.1/reference/web/servlet.html
- Using the `@SpringBootApplication` Annotation (Spring Boot 4.1): https://docs.spring.io/spring-boot/4.1/reference/using/using-the-springbootapplication-annotation.html
- `@SpringBootApplication` Javadoc (Spring Boot 4.1.3 API): https://docs.spring.io/spring-boot/4.1/api/java/org/springframework/boot/autoconfigure/SpringBootApplication.html
- Embedded Web Servers (`server.port` — Spring Boot 4.1): https://docs.spring.io/spring-boot/4.1/how-to/webserver.html
