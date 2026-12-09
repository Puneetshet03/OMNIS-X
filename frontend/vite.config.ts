
import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), "");

  const apiTarget =
    process.env.API_PROXY_TARGET ||
    env.API_PROXY_TARGET ||
    process.env.VITE_API_URL ||
    env.VITE_API_URL ||
    "http://127.0.0.1:8000";

  return {
    // GitHub repository deployment path
    base: "/OMNIS-X/",

    plugins: [react(), tailwindcss()],

    server: {
      port: 5173,
      host: true,
      allowedHosts: true,
      proxy: {
        "/api": {
          target: apiTarget,
          changeOrigin: true,
          ws: true,
        },
      },
    },
  };
});
