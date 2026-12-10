import { defineConfig } from 'vite'

export default defineConfig({
  server: {
    host: '127.0.0.1',
    proxy: {
      '/proizvodi': 'http://127.0.0.1:8080',
      '/narudzbe': 'http://127.0.0.1:8081',
      '/placanja': 'http://127.0.0.1:8082',
    },
  },
})
