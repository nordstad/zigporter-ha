import { playwrightLauncher } from "@web/test-runner-playwright";

export default {
  files: "tests/js/**/*.test.js",
  nodeResolve: true,
  browsers: [
    playwrightLauncher({ product: "chromium" }),
    playwrightLauncher({ product: "firefox" }),
  ],
  coverage: true,
  coverageConfig: {
    include: ["custom_components/zigporter/static/**/*.js"],
    exclude: ["custom_components/zigporter/static/vendor/**"],
    threshold: { statements: 100, branches: 100, functions: 100, lines: 100 },
  },
};
