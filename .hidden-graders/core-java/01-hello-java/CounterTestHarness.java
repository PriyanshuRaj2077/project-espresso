import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;

public class CounterTestHarness {

    private static String captureStdout(Runnable action) {
        PrintStream original = System.out;
        ByteArrayOutputStream baos = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(baos, true, StandardCharsets.UTF_8)) {
            System.setOut(capture);
            action.run();
            capture.flush();
        } finally {
            System.setOut(original);
        }
        return baos.toString(StandardCharsets.UTF_8).replace("\r\n", "\n");
    }

    private static String clip(String value) {
        if (value == null) {
            return "<null>";
        }
        String singleLine = value.replace("\n", "\\n");
        return singleLine.length() > 70 ? singleLine.substring(0, 67) + "..." : singleLine;
    }

    private static void emit(String taskId, boolean passed, String message) {
        System.out.println("RESULT|" + taskId + "|" + (passed ? "PASS" : "FAIL") + "|" + message.replace("|", "/"));
    }

    private static void checkTask1() {
        String out = captureStdout(Counter::printBanner);
        String expected = "=== TAPRI COUNTER ===\nFresh Chai Ready\n";
        if (expected.equals(out)) {
            emit("task-1", true, "printBanner() printed the exact 2-line Tapri Counter header.");
        } else if (out.isEmpty()) {
            emit("task-1", false, "printBanner() produced empty stdout; expected 2 header lines.");
        } else {
            emit("task-1", false, "printBanner() output mismatch. Captured stdout: '" + clip(out) + "'.");
        }
    }

    private static void checkTask2() {
        String[] stations = { "NDLS", "BPL", "CSMT" };
        for (String code : stations) {
            String actual = Counter.stationGreeting(code);
            String expected = "Welcome to Tapri, Platform " + code + "!";
            if (!expected.equals(actual)) {
                emit(
                    "task-2",
                    false,
                    "stationGreeting(\"" + code + "\") returned '" + clip(actual) + "'; check greeting format and station interpolation."
                );
                return;
            }
        }
        emit("task-2", true, "stationGreeting() handled sample and unseen station codes.");
    }

    private static void checkTask3() {
        String[] items = { "Masala Chai", "Elaichi Tea", "Bun Maska" };
        int[] prices = { 20, 25, 35 };
        for (int i = 0; i < items.length; i++) {
            String actual = Counter.formatMenuLine(items[i], prices[i]);
            String expected = items[i] + " - \u20b9" + prices[i];
            if (!expected.equals(actual)) {
                emit(
                    "task-3",
                    false,
                    "formatMenuLine(\"" + items[i] + "\", " + prices[i] + ") returned '" + clip(actual) + "'; check spacing and ₹ formatting."
                );
                return;
            }
        }
        emit("task-3", true, "formatMenuLine() formatted sample and unseen items with ₹.");
    }

    private static void checkTask4() {
        String[] stations = { "NDLS", "HWH" };
        for (String code : stations) {
            String out = captureStdout(() -> Counter.printFullMenu(code));
            String expected = String.join(
                "\n",
                "=== TAPRI COUNTER ===",
                "Fresh Chai Ready",
                "Welcome to Tapri, Platform " + code + "!",
                "Masala Chai - \u20b920",
                "Ginger Tea - \u20b915",
                "Cutting Chai - \u20b910"
            ) + "\n";
            if (!expected.equals(out)) {
                if (out.isEmpty()) {
                    emit("task-4", false, "printFullMenu(\"" + code + "\") produced empty stdout; expected 6 lines.");
                } else {
                    String[] actualLines = out.split("\n", -1);
                    int nonEmptyLines = out.endsWith("\n") ? actualLines.length - 1 : actualLines.length;
                    emit(
                        "task-4",
                        false,
                        "printFullMenu(\"" + code + "\") mismatch (got " + nonEmptyLines + " line(s); captured: '" + clip(out) + "')."
                    );
                }
                return;
            }
        }
        emit("task-4", true, "printFullMenu() printed all 6 expected lines for sample and unseen stations.");
    }

    private static void checkTask5Code() {
        String[] actual = Counter.predictPrintOutput();
        String[] expected = { "Chai Ready", "Price: \u20b920", "Done" };
        if (actual == null) {
            System.out.println("TASK5_CODE|FAIL|predictPrintOutput() returned null.");
        } else if (!Arrays.equals(expected, actual)) {
            System.out.println(
                "TASK5_CODE|FAIL|predictPrintOutput() returned " + actual.length
                    + " element(s): " + clip(Arrays.toString(actual)) + "."
            );
        } else {
            System.out.println("TASK5_CODE|PASS|predictPrintOutput() matched all 3 console lines.");
        }
    }

    public static void main(String[] args) {
        checkTask1();
        checkTask2();
        checkTask3();
        checkTask4();
        checkTask5Code();
    }
}
