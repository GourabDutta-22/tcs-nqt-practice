# NQT Practice Lab

A static personal practice website. Deploy **index.html** and **questions.js** together in the same directory. No backend, npm, or build step is required.

## Deploy
- Netlify: drag the directory containing the two files into Netlify's manual deploy interface.
- GitHub Pages: commit the two files to a repository, then enable Pages from the main branch's root in Settings → Pages.
- Local testing: serve the folder with any static HTTP server (for example, Python's http.server); open the served address in a browser.

## Practice
Ninja has 35 minutes per question; Digital & Prime has 55. Start the timer or run code to start it automatically. Submit all tests to stop the timer. A late solve is amber. Code, language, start time and progress are stored in browser localStorage. Reset code only replaces the selected language's template.

Python loads Pyodide 0.27.7 from jsDelivr inside a dedicated worker. Python and JavaScript runs are isolated from the main UI thread, with a total run deadline of 30 and 8 seconds respectively. JavaScript receives the complete stdin as `input` and writes via `print(...values)`. C++ and Java use Judge0 batch submissions with polling. The default public endpoint is configurable; service availability, CORS, and quotas may prevent execution. No API secrets should be added to static files. Only run trusted personal code. The worker is not a hardened security sandbox.

LeetCode cannot be embedded or called from a browser for judging this app. Links open the corresponding problem externally; Second Largest links to a related variant (#414), not an exact equivalent. This is independent practice, not an official TCS or LeetCode service. The statements and tests are custom.

## Test generation
Run `python generate_tests.py` to regenerate questions.js from deterministic reference solutions. The script is optional at deployment time. Every question has two visible samples and hidden tests. Large arrays contain up to 100,000 elements. Hidden tests are not secret because all data is shipped to the browser. Output comparison ignores trailing whitespace per line and at the end. Performance results depend on the device and Judge0 limits.
