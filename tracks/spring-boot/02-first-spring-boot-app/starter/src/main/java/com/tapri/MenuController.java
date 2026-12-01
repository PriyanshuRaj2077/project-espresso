package com.tapri;

import java.util.List;

// TODO Tasks 1-4: Annotate this class as a REST controller and map the endpoints below.
public class MenuController {

    private static final List<MenuItem> MENU = List.of(
        new MenuItem("Masala chai", 40),
        new MenuItem("Ginger tea", 30),
        new MenuItem("Cutting chai", 20),
        new MenuItem("Parle-G", 10)
    );

    // TODO Task 1: GET /ping -> plain text "pong"
    public String ping() {
        return "";
    }

    // TODO Task 2: GET /menu -> JSON array of all MENU items in order
    public List<MenuItem> getMenu() {
        return List.of();
    }

    // TODO Task 3: GET /hello/{station} -> plain text "Welcome to Tapri Cloud, <station>"
    public String helloStation(String station) {
        return "";
    }

    // TODO Task 4: GET /menu/under?price=N -> JSON array of items with price < N in menu order
    public List<MenuItem> menuUnderPrice(int price) {
        return List.of();
    }
}
