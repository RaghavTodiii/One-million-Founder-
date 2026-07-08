import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# The section starts with:
# <section class="section is-full"><div class="w-layout-blockcontainer container testimonial-container w-container"><section zts-name="testimonials" class="zts-testimonials">
# and ends with: </section></div></section>
# Let's find this exactly.

pattern = re.compile(r'<section class="section is-full"><div class="w-layout-blockcontainer container testimonial-container w-container">.*?</div></section></div></section>', re.DOTALL)

match = pattern.search(content)
if match:
    print(f"Found testimonial section! Length: {len(match.group(0))}")
    new_content = content[:match.start()] + content[match.end():]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Section removed successfully.")
else:
    print("Testimonial section not found.")
