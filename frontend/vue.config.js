const path = require("path");
const DirectoryNamedWebpackPlugin = require('directory-named-webpack-plugin');

module.exports = {
  transpileDependencies: [
    "vuetify"
  ],
  configureWebpack: {
    resolve: {
      alias: {
        "@": path.resolve(__dirname, 'src')
      },
      plugins: [
        new DirectoryNamedWebpackPlugin(true)
      ],
      extensions: ['.js', '.vue']
    }
  },
}