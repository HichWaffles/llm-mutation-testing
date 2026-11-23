import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

// Built into dist/, which FastAPI serves. `npm run dev` proxies the API to the running server.
export default defineConfig({
  plugins: [react(), tailwindcss()],
  base: "/",
  server: { port: 5173, proxy: { "/api": "http://localhost:8765" } },
  build: { outDir: "dist", emptyOutDir: true },
});
