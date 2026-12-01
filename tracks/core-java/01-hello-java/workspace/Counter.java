public class Counter {

    // Task 1: Print the 2-line Tapri Counter welcome banner.
    public static void printBanner() {
        // TODO: Print "=== TAPRI COUNTER ===" and "Fresh Chai Ready" on separate lines
    }

    // Task 2: Return "Welcome to Tapri, Platform <stationCode>!"
    public static String stationGreeting(String stationCode) {
        // TODO: Build and return the greeting for the given stationCode
        return "";
    }

    // Task 3: Return "<item> - ₹<price>"
    public static String formatMenuLine(String item, int price) {
        // TODO: Format the menu line with item name and ₹ price
        return "";
    }

    // Task 4: Print the banner, station greeting, and the 3 menu items in order.
    public static void printFullMenu(String stationCode) {
        // TODO: Combine printBanner(), stationGreeting(stationCode), and formatMenuLine(...)
    }

    // Task 5 (Interview): Return the exact console output lines from the snippet in lesson.md.
    public static String[] predictPrintOutput() {
        // TODO: Return each printed console line as an element of a String[]
        return new String[0];
    }

    public static void main(String[] args) {
        printFullMenu("NDLS");
    }
}
