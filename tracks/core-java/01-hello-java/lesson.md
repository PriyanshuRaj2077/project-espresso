# Core Java 01 — Hello, Java (Tapri Counter Board)

## 1. Problem Context

Every railway platform tea stall ("tapri") writes its daily menu on a small chalkboard. One counter writes `Masala Chai Rs.20`, another writes `masala chai = 20/-`, and another forgets which platform you are standing on. When passengers rush between trains, messy signage slows down orders.

Your job is to build `Counter.java` — a single-file Java 25 utility that standardizes the welcome banner, platform greeting, `₹`-formatted menu lines, and full counter display.

---

## 2. Concise Concept Lesson

### File & Class Naming
In Java, a `public class Counter` **must** live in a file named `Counter.java` (matching case).

### Launching Directly on Java 25
Every standalone Java program starts inside `main`:

```java
public class Greeter {
    public static void main(String[] args) {
        System.out.println("Hello from Java 25!");
    }
}
```

On Java 25, you can run a single `.java` file directly without invoking `javac` manually:

```powershell
java Counter.java
```

### `print`, `println`, and `printf`
`System.out` provides three primary output methods:
- `System.out.print(text)` — writes `text` and leaves the cursor on the **same line**.
- `System.out.println(text)` — writes `text` and then appends a **line break**, moving the cursor to the **next line**.
- `System.out.printf(format, args...)` — writes formatted text using placeholders like `%s` (string) and `%d` (integer), without an automatic newline unless you include `%n`.

### Returning `String` from `static` Methods
Instead of printing everything immediately, reusable helper methods often return a `String`:

```java
public static String tag(String name, int qty) {
    return String.format("%s x%d", name, qty);
}
```

Calling `tag("Samosa", 2)` returns `"Samosa x2"`, which another method can print or test directly.

---

## 3. Your Turn

Open `tracks/core-java/01-hello-java/workspace/Counter.java` and complete all 5 tasks. Run `java Counter.java` inside `workspace/` to preview your output, and run `.\cli\lab.cmd check core-java/01-hello-java` to verify.

### Task 1 — `printBanner()`
Implement `public static void printBanner()` so it prints these **two** exact lines using `System.out.println`:
```text
=== TAPRI COUNTER ===
Fresh Chai Ready
```

### Task 2 — `stationGreeting(String stationCode)`
Implement `public static String stationGreeting(String stationCode)` so it returns:
```text
Welcome to Tapri, Platform <stationCode>!
```
Example: `stationGreeting("NDLS")` returns `"Welcome to Tapri, Platform NDLS!"`. Must work for any station code passed in.

### Task 3 — `formatMenuLine(String item, int price)`
Implement `public static String formatMenuLine(String item, int price)` so it returns:
```text
<item> - ₹<price>
```
Example: `formatMenuLine("Masala Chai", 20)` returns `"Masala Chai - ₹20"`. Must work for any item name and integer price.

### Task 4 — `printFullMenu(String stationCode)`
Implement `public static void printFullMenu(String stationCode)` so it prints the full 6-line counter board for the given `stationCode` by combining your helpers:
1. The 2-line banner from `printBanner()`
2. The station greeting from `stationGreeting(stationCode)`
3. These 3 menu lines (via `formatMenuLine(...)`) in exact order:
   - `Masala Chai - ₹20`
   - `Ginger Tea - ₹15`
   - `Cutting Chai - ₹10`

Example output for `printFullMenu("NDLS")`:
```text
=== TAPRI COUNTER ===
Fresh Chai Ready
Welcome to Tapri, Platform NDLS!
Masala Chai - ₹20
Ginger Tea - ₹15
Cutting Chai - ₹10
```

---

## 4. Interview Defense

### Task 5 — `predictPrintOutput()` + `answer.txt`
Kabir stops by your counter and shows you this Java snippet:

```java
System.out.print("Chai");
System.out.print(" ");
System.out.println("Ready");
System.out.print("Price: ");
System.out.println("₹20");
System.out.print("Done");
```

1. In `Counter.java`, implement `public static String[] predictPrintOutput()` returning a `String[]` containing the exact console lines produced by that snippet (without trailing `\n` characters inside each array element).
2. In `workspace/answer.txt`, explain **why** those lines appear that way — clearly describing how `System.out.print` differs from `System.out.println` in terms of cursor movement and newlines.

---

## Official References
- `java.io.PrintStream` (`print`, `println`, `printf` — Java SE 25 & JDK 25): https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintStream.html
- `java.lang.System` (`System.out` — Java SE 25 & JDK 25): https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/System.html
- `java.lang.String` (`String.format` — Java SE 25 & JDK 25): https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html
