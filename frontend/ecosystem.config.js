module.exports = {
  apps: [
    {
      name: "vuejs",
      script: "./node_modules/@vue/cli-service/bin/vue-cli-service.js",
      args: "serve --port=8000",
      watch: true,
      instances: 4,
      exec_mode: "cluster",
      env_production: {
        NODE_ENV: "production",
      },
      env_development: {
        NODE_ENV: "development",
      },
    },
  ],
};
