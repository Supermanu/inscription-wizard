
const path = require("path");
const exclusions = /node_modules/;
const MiniCssExtractPlugin = require("mini-css-extract-plugin");
const CssMinimizerPlugin = require('css-minimizer-webpack-plugin');
const { VueLoaderPlugin } = require("vue-loader");

module.exports =
{
    entry: {
        app: "./assets/index.js",
        resubscribe: "./assets/resubscribe.js",
    },
    output: {
        path: path.resolve("./static/"),
        publicPath: "/static/",
        filename: "[name].js",
        chunkFilename: "[id]-[chunkhash].js",
    },
    module: {
        rules: [
            {
                test: /\.vue$/,
                use: "vue-loader"
            },
            {
                test: /.*/,
                include: path.resolve(__dirname, "assets/img"),
                exclude: exclusions,
                options: {
                    context: path.resolve(__dirname, "assets/"),
                    name: "[path][name].[ext]",
                },
                loader: "file-loader",
            },
            {
                test: /\.css$/,
                use: [
                    MiniCssExtractPlugin.loader,
                    "css-loader"
                ]
            },
            { test: /\.js$/, exclude: /node_modules/, loader: "babel-loader" },
        ],
    },
    plugins: [
        new MiniCssExtractPlugin(),
        new VueLoaderPlugin(),
    ],
    optimization: {
        minimizer: [
            `...`,
            new CssMinimizerPlugin(),
        ],
    },
};
