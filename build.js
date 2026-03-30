const fs = require('fs');
const path = require('path');
const esbuild = require('esbuild');

const JS_DIR = path.join(__dirname, 'app', 'static', 'js');
const DIST_DIR = path.join(__dirname, 'app', 'static', 'dist');

const files = [
    'utils.js',
    'components.js',
    'quiz-handler.js',
    'data-helpers.js',
    'render-fundamental.js',
    'render-technical.js',
    'render-industry.js',
    'render-attribution.js',
    'render-judgment.js',
    'results-renderer.js',
    'form-handler.js',
    'form-enhancements.js',
    'progressive-disclosure.js',
    'interactivity.js',
    'accessibility.js',
    'user-guidance.js',
    'mobile.js',
    'scrollytelling.js'
];

let mergedContent = '';

for (const file of files) {
    const filePath = path.join(JS_DIR, file);
    mergedContent += fs.readFileSync(filePath, 'utf8') + '\n\n';
}

if (!fs.existsSync(DIST_DIR)){
    fs.mkdirSync(DIST_DIR, { recursive: true });
}

const bundledPath = path.join(DIST_DIR, 'bundle.js');

esbuild.transform(mergedContent, {
    minify: true,
    target: 'es2020'
}).then(result => {
    fs.writeFileSync(bundledPath, result.code);
    console.log(`Successfully built ${bundledPath} (${(result.code.length / 1024).toFixed(2)} kb)`);
}).catch(e => {
    console.error(e);
    process.exit(1);
});
