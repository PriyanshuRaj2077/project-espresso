package com.tapri;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.core.annotation.AnnotatedElementUtils;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;
import org.springframework.web.bind.annotation.RestController;

import static org.assertj.core.api.Assertions.assertThat;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.content;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class MenuControllerStandaloneTest {

    private MockMvc mockMvc;

    @BeforeEach
    void setUp() {
        mockMvc = MockMvcBuilders.standaloneSetup(new MenuController()).build();
    }

    private static void requireRestController() {
        assertThat(AnnotatedElementUtils.hasAnnotation(MenuController.class, RestController.class))
            .as("MenuController must be annotated with @RestController")
            .isTrue();
    }

    @Test
    void task1PingEndpoint() throws Exception {
        requireRestController();
        mockMvc.perform(get("/ping"))
            .andExpect(status().isOk())
            .andExpect(content().contentTypeCompatibleWith(MediaType.TEXT_PLAIN))
            .andExpect(content().string("pong"));
    }

    @Test
    void task2MenuEndpoint() throws Exception {
        requireRestController();
        mockMvc.perform(get("/menu"))
            .andExpect(status().isOk())
            .andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_JSON))
            .andExpect(jsonPath("$.length()").value(4))
            .andExpect(jsonPath("$[0].name").value("Masala chai"))
            .andExpect(jsonPath("$[0].price").value(40))
            .andExpect(jsonPath("$[1].name").value("Ginger tea"))
            .andExpect(jsonPath("$[1].price").value(30))
            .andExpect(jsonPath("$[2].name").value("Cutting chai"))
            .andExpect(jsonPath("$[2].price").value(20))
            .andExpect(jsonPath("$[3].name").value("Parle-G"))
            .andExpect(jsonPath("$[3].price").value(10));
    }

    @Test
    void task3HelloStationEndpoint() throws Exception {
        requireRestController();
        for (String station : new String[] { "BPL", "NDLS" }) {
            mockMvc.perform(get("/hello/" + station))
                .andExpect(status().isOk())
                .andExpect(content().contentTypeCompatibleWith(MediaType.TEXT_PLAIN))
                .andExpect(content().string("Welcome to Tapri Cloud, " + station));
        }
    }

    @Test
    void task4MenuUnderPriceEndpoint() throws Exception {
        requireRestController();
        mockMvc.perform(get("/menu/under").param("price", "10"))
            .andExpect(status().isOk())
            .andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_JSON))
            .andExpect(jsonPath("$.length()").value(0));

        mockMvc.perform(get("/menu/under").param("price", "30"))
            .andExpect(status().isOk())
            .andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_JSON))
            .andExpect(jsonPath("$.length()").value(2))
            .andExpect(jsonPath("$[0].name").value("Cutting chai"))
            .andExpect(jsonPath("$[0].price").value(20))
            .andExpect(jsonPath("$[1].name").value("Parle-G"))
            .andExpect(jsonPath("$[1].price").value(10));

        mockMvc.perform(get("/menu/under").param("price", "50"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.length()").value(4));

        mockMvc.perform(get("/menu/under"))
            .andExpect(status().isBadRequest());

        mockMvc.perform(get("/menu/under").param("price", "abc"))
            .andExpect(status().isBadRequest());
    }
}
