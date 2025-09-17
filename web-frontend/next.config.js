//next.config.js
const withLess = require('next-with-less');

module.exports = withLess({
    reactStrictMode: false,
    lessLoaderOptions: {
        lessOptions: {},
    },
});
