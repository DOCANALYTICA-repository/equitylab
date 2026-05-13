import re

with open('app/static/dist/bundle.js', 'r') as f:
    content = f.read()

# We know the function starts with `function renderIndustryContext(e)`
# and we need all industry related functions.
match = re.search(r'(function renderIndustryContext\(e\).*?)(function [a-zA-Z]+\(|const [a-zA-Z]+ =)', content, re.DOTALL)
if match:
    # This might match the beginning of the next function.
    # Let's use a simpler approach.
    pass

