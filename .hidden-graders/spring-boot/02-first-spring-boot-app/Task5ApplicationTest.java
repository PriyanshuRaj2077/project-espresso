package com.tapri;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.boot.SpringBootConfiguration;
import org.springframework.boot.autoconfigure.EnableAutoConfiguration;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.context.ConfigurableApplicationContext;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.core.annotation.AnnotatedElementUtils;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.fail;

class Task5ApplicationTest {

    @Test
    void task5SpringBootApplicationAndContext() {
        List<String> missing = new ArrayList<>();
        if (!AnnotatedElementUtils.hasAnnotation(TapriApplication.class, SpringBootConfiguration.class)) {
            missing.add("@SpringBootConfiguration");
        }
        if (!AnnotatedElementUtils.hasAnnotation(TapriApplication.class, EnableAutoConfiguration.class)) {
            missing.add("@EnableAutoConfiguration");
        }
        if (!AnnotatedElementUtils.hasAnnotation(TapriApplication.class, ComponentScan.class)) {
            missing.add("@ComponentScan");
        }
        if (!missing.isEmpty()) {
            fail("TapriApplication is missing: " + String.join(", ", missing));
        }

        try (ConfigurableApplicationContext ctx = new SpringApplicationBuilder(TapriApplication.class)
                .properties("server.port=0")
                .run()) {
            assertThat(ctx.getBean(MenuController.class)).isNotNull();
        }
    }
}
