THERMOPLAST  |  Storefront
The deployable site is at the repository root. No installation or build is needed for the supplied files.

To change the site and regenerate it, use Python 3.12 and Pillow. Open the generator directory and run python build.py. The generator writes dist/ and copies generated files to the repository root. Keep a backup before replacing generated files.

config.json holds the factory contacts, website address, map, Facebook and WhatsApp.
data.py holds product categories, catalogue records, FAQs and the blog index.
blog_i18n.py contains the four existing articles. The homepage uses those four posts.
storefront.py renders static HTML, metadata and catalogue indexes in all three languages.
store_text.py contains storefront copy. xl_data.json and xlat.py handle catalogue translations and FAQs.
store_svg.py contains the icons. store.css and js/store.js handle layout and interactions.
src_img/store/ contains responsive illustration assets and smaller category images. The homepage villa is an illustrative AI image, not an installed project. It is separate from the original catalogue photographs. Fonts and licences are under fonts/store/.
The original product records and source photos and the generator's excluded visualizations have been retained.
The search index is generated as js/shop-ka.js, js/shop-en.js and js/shop-ru.js.

Quote requests use the phone number, WhatsApp URL and email in config.json. Website visitors choose which messaging app to use, review a draft and send it themselves. The project list uses localStorage and the optional note uses sessionStorage. There is no backend, registration, purchase or payment. Each selection uses its category and model path because catalogue codes alone are not unique.
