import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  base: '/Healthy-Little-Plate/',
  plugins: [react()],
  server: {
    port: 5173,
    open: true,
    base: '/Healthy-Little-Plate/',

  }
});

  