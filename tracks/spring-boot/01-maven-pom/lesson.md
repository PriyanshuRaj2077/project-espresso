# Spring Boot 01 — Maven & the `pom.xml` (Tapri Cloud Build File)

## 1. Problem Context

The Tapri Cloud backend repository was bootstrapped from an old template. Its `pom.xml` still uses `org.example` coordinates, targets Java 17, has no Spring Boot parent BOM, lacks the Spring Boot 4 modular web starter, and has no `prod` launch profile.

Before writing a single `@RestController`, you need a clean, valid Spring Boot **4.1.3** + **Java 25** `pom.xml`.

---

## 2. Concise Concept Lesson

### Coordinates (`groupId`, `artifactId`, `version`)
Every Maven project has unique coordinates:
- `groupId`: reverse-domain organization/project prefix (e.g., `com.tapri`)
- `artifactId`: artifact/module name (e.g., `tapri-cloud`)
- `version`: build version (e.g., `0.0.1-SNAPSHOT`)

### Spring Boot Parent POM & BOM
Adding `spring-boot-starter-parent` as `<parent>` gives your project:
- A curated Bill of Materials (`<dependencyManagement>`) pinning compatible versions of Spring Framework, Tomcat, Jackson 3, JUnit 6, and AssertJ.
- Pre-configured compiler, resource filtering, and plugin defaults.
- Setting `<relativePath/>` (an empty self-closing tag) tells Maven not to search `../pom.xml` on disk first and instead resolve the parent from your local/remote repository.

### Spring Boot 4 Modular Starters
Spring Boot 4 split monolithic web starters into focused modules:
- Use **`spring-boot-starter-webmvc`** for Spring MVC REST APIs (never the legacy `spring-boot-starter-web`).
- Use **`spring-boot-starter-webmvc-test`** with `<scope>test</scope>` for `@WebMvcTest`, `MockMvc`, JUnit, AssertJ, and Mockito.
- Omit `<version>` on Spring Boot managed starters so the parent BOM controls their exact versions.

### Maven Profiles
A `<profile>` inside `<profiles>` lets you attach environment-specific properties or build tweaks, such as setting `<spring-boot.run.profiles>prod</spring-boot.run.profiles>` inside a `prod` profile.

---

## 3. Your Turn

Edit `tracks/spring-boot/01-maven-pom/workspace/pom.xml` and `workspace/answer.txt`. Run `.\cli\lab.cmd check spring-boot/01-maven-pom` to verify offline.

### Task 1 — Project Coordinates
Set the project coordinates in `pom.xml` to:
- `<groupId>com.tapri</groupId>`
- `<artifactId>tapri-cloud</artifactId>`
- `<version>0.0.1-SNAPSHOT</version>`

### Task 2 — Spring Boot 4.1.3 Parent POM
Add a `<parent>` block pointing to:
- `groupId`: `org.springframework.boot`
- `artifactId`: `spring-boot-starter-parent`
- `version`: `4.1.3`
- empty `<relativePath/>`

### Task 3 — Java 25 LTS Property
Inside `<properties>`, update `<java.version>` from `17` to `25`.

### Task 5 — WebMVC Test Starter (`test` scope)
Inside `<dependencies>`, add `org.springframework.boot:spring-boot-starter-webmvc-test` with `<scope>test</scope>` and **no** `<version>` tag.

### Task 6 — `prod` Maven Profile
Add a `<profiles>` section containing a `<profile>` with:
- `<id>prod</id>`
- `<properties>` containing `<spring-boot.run.profiles>prod</spring-boot.run.profiles>`

---

## 4. Interview Defense

### Task 4 — `spring-boot-starter-webmvc` + BOM Mechanism (`answer.txt`)
1. In `pom.xml`, add `org.springframework.boot:spring-boot-starter-webmvc` inside `<dependencies>` with **no** `<version>` tag and default compile scope (do **not** use `spring-boot-starter-web`).
2. In `workspace/answer.txt`, explain:
   - **Who** selects the exact version for `spring-boot-starter-webmvc` when `<version>` is omitted (mention the parent POM / BOM / `<dependencyManagement>`).
   - **What happens** to your managed dependencies when you upgrade the Spring Boot `<parent>` version in the future.

---

## Official References
- Build Systems & Modular Starters (`spring-boot-starter-webmvc` — Spring Boot 4.1): https://docs.spring.io/spring-boot/4.1/reference/using/build-systems.html
- Using the Spring Boot Maven Plugin (`spring-boot-starter-parent`, `spring-boot-maven-plugin` — Spring Boot 4.1): https://docs.spring.io/spring-boot/4.1/maven-plugin/using.html
- Running Your Application with Maven (`spring-boot:run`, `spring-boot.run.profiles` — Spring Boot 4.1): https://docs.spring.io/spring-boot/4.1/maven-plugin/run.html
