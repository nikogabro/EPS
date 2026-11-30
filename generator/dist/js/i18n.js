(function () {
  var STORAGE_KEY = "eps-lang";
  var SUPPORTED = ["ka", "en", "ru"];

  var T = {
    ka: {
      "brand.name": "თერმოპლასტი",
      "brand.factory": "ქარხანა",
      "nav.products": "პროდუქცია",
      "nav.blog": "ბლოგი",
      "nav.contact": "კონტაქტი",
      "nav.menu": "მენიუ",
      "nav.main": "მთავარი მენიუ",
      "footer.contact": "კონტაქტი",
      "footer.products": "პროდუქცია",
      "footer.site": "საიტი",
      "footer.home": "მთავარი",
      "footer.catalog": "კატალოგი",
      "footer.copy": "EPS დეკორატიული ფასადის ელემენტები, საქართველო.",
      "crumbs.home": "მთავარი",
      "crumbs.aria": "ბილიკი",
      "cta.price": "ფასის მოთხოვნა",
      "cta.request": "მოითხოვეთ ფასი",
      "cta.catalog": "კატალოგის ნახვა",
      "home.kicker": "საქართველო · EPS წარმოება",
      "home.h1": "EPS დეკორატიული ელემენტები ფასადისთვის",
      "home.lead": "კარნიზები, სვეტები, პანელები, ჩარჩოები და კრონშტეინები EPS-ისგან. წარმოება საქართველოშია, მიწოდება მთელ ქვეყანაში.",
      "home.meta.cats": "კატეგორია",
      "home.meta.products": "პროდუქტი",
      "home.meta.material": "მასალა",
      "home.cat.eyebrow": "კატალოგი",
      "home.cat.h2": "პროდუქციის კატეგორიები",
      "home.cat.lead": "აირჩიეთ კატეგორია, შემდეგ პროდუქტი – მის გვერდზე ნახავთ ხელმისაწვდომ ზომებს.",
      "home.gal.eyebrow": "პორტფოლიო",
      "home.gal.h2": "ფასადის მაგალითები",
      "home.why.eyebrow": "უპირატესობები",
      "home.why.h2": "რატომ EPS",
      "home.why.1.t": "მსუბუქია",
      "home.why.1.p": "ელემენტები ფასადს დიდ დატვირთვას არ უმატებს და მათი აწევა და დამაგრება მარტივია.",
      "home.why.2.t": "სწრაფი მონტაჟი",
      "home.why.2.p": "დამაგრება ხდება წებოვანი ხსნარით, საჭიროებისამებრ დუბელებით.",
      "home.why.3.t": "ბევრი ფორმა",
      "home.why.3.p": "პროფილები, სვეტები, კუთხის ქვები, კრონშტეინები და ორნამენტული ელემენტები.",
      "home.why.4.t": "ადგილობრივი წარმოება",
      "home.why.4.p": "ზომებისა და ვადების დაზუსტება შეგიძლიათ პირდაპირ მწარმოებელთან.",
      "home.order.eyebrow": "შეკვეთა",
      "home.order.h2": "როგორ შევუკვეთოთ",
      "home.order.1": "გამოგვიგზავნეთ ფასადის ფოტო, ნახაზი ან სასურველი მოდელების სია.",
      "home.order.2": "დავაზუსტებთ ზომებს, რაოდენობასა და ვადას.",
      "home.order.3": "გაგიგზავნით ფასს.",
      "home.order.4": "დადასტურების შემდეგ ვამზადებთ და გიგზავნით შეკვეთას.",
      "home.blog.eyebrow": "პუბლიკაციები",
      "home.blog.h2": "ბლოგი",
      "home.blog.all": "ყველა სტატია →",
      "home.blog.read": "წაკითხვა →",
      "home.blog.meta": "სტატია",
      "home.faq.eyebrow": "კითხვები",
      "home.faq.h2": "ხშირად დასმული კითხვები",
      "home.cta.eyebrow": "კონტაქტი",
      "home.cta.h2": "ფასის მოთხოვნა",
      "home.cta.lead": "გამოგვიგზავნეთ ფასადის ფოტო, ნახაზი ან მოდელების სია და დაგიზუსტებთ ფასს, ზომებსა და ვადას.",
      "products.count": "პროდუქტი",
      "products.eyebrow": "კატალოგი",
      "products.h1": "EPS ფასადის დეკორის კატალოგი",
      "products.lead": "12 კატეგორია: კარნიზებიდან სვეტებამდე და ფასადის პანელებამდე. თითოეული პროდუქტის გვერდზე ნახავთ ზომებს.",
      "contact.eyebrow": "დაგვიკავშირდით",
      "contact.h1": "კონტაქტი",
      "contact.lead": "გამოგვიგზავნეთ ფასადის ფოტო, ნახაზი ან მოდელების სია და დაგიზუსტებთ ფასს, ზომებსა და ვადას.",
      "contact.phone": "ტელეფონი",
      "contact.email": "ელფოსტა",
      "contact.address": "მისამართი",
      "contact.hours": "სამუშაო საათები",
      "contact.whatsapp": "WhatsApp",
      "contact.write": "მოგვწერეთ",
      "blog.eyebrow": "პუბლიკაციები",
      "blog.h1": "ბლოგი: EPS ფასადის დეკორი",
      "blog.lead": "რჩევები ფასადის დეკორის არჩევის, გამოყენებისა და მონტაჟის შესახებ.",
      "prod.eyebrow": "პროდუქტი",
      "prod.sizes": "ზომები",
      "prod.model": "მოდელი",
      "prod.size": "ზომა",
      "prod.related": "მსგავსი პროდუქტები",
      "prod.desc": "აღწერა და გამოყენება",
      "cat.eyebrow": "კატეგორია",
      "cat.others": "სხვა კატეგორიები",
      "cat.khis-panelebi": "ხის პანელები",
      "cat.inqeqciuri-panelebi": "ფაქტურიანი ფასადის პანელები (4 სმ)",
      "cat.kutxis-qvebi": "კუთხის ქვები",
      "cat.fanjris-charchoebi": "ფანჯრის ჩარჩოები",
      "cat.sartulis-karnizebi": "სართულის კარნიზები",
      "cat.ornamentuli-sartulis-karnizebi": "ორნამენტული სართულის კარნიზები",
      "cat.fanjris-qveda-charchoebi": "ფანჯრის ქვედა ჩარჩოები",
      "cat.ornamentuli-gvirgvinebi": "ორნამენტული გვირგვინები",
      "cat.parapetebi": "პარაპეტები და ქუდები",
      "cat.svetebi": "სვეტები",
      "cat.kronshteinebi": "კრონშტეინები",
      "cat.chiris-filebi": "ჭერის ფილები",
      "lang.label": "ენა"
    },
    en: {
      "brand.name": "Thermoplast",
      "brand.factory": "Factory",
      "nav.products": "Products",
      "nav.blog": "Blog",
      "nav.contact": "Contact",
      "nav.menu": "Menu",
      "nav.main": "Main menu",
      "footer.contact": "Contact",
      "footer.products": "Products",
      "footer.site": "Site",
      "footer.home": "Home",
      "footer.catalog": "Catalog",
      "footer.copy": "EPS decorative facade elements, Georgia.",
      "crumbs.home": "Home",
      "crumbs.aria": "Breadcrumb",
      "cta.price": "Request a quote",
      "cta.request": "Request a quote",
      "cta.catalog": "View catalog",
      "home.kicker": "Georgia · EPS manufacturing",
      "home.h1": "EPS decorative elements for facades",
      "home.lead": "Cornices, columns, panels, frames and brackets from EPS. Made in Georgia, delivered nationwide.",
      "home.meta.cats": "Categories",
      "home.meta.products": "Products",
      "home.meta.material": "Material",
      "home.cat.eyebrow": "Catalog",
      "home.cat.h2": "Product categories",
      "home.cat.lead": "Choose a category, then a product — each product page lists available sizes.",
      "home.gal.eyebrow": "Portfolio",
      "home.gal.h2": "Facade examples",
      "home.why.eyebrow": "Benefits",
      "home.why.h2": "Why EPS",
      "home.why.1.t": "Lightweight",
      "home.why.1.p": "Elements add little load to the facade and are easy to lift and install.",
      "home.why.2.t": "Fast installation",
      "home.why.2.p": "Fixed with adhesive mortar and, when needed, mechanical anchors.",
      "home.why.3.t": "Many shapes",
      "home.why.3.p": "Profiles, columns, quoins, brackets and ornamental elements.",
      "home.why.4.t": "Local production",
      "home.why.4.p": "Confirm sizes and lead times directly with the manufacturer.",
      "home.order.eyebrow": "Ordering",
      "home.order.h2": "How to order",
      "home.order.1": "Send us a facade photo, drawing or list of preferred models.",
      "home.order.2": "We confirm sizes, quantities and lead time.",
      "home.order.3": "We send you a quote.",
      "home.order.4": "After confirmation we manufacture and deliver the order.",
      "home.blog.eyebrow": "Articles",
      "home.blog.h2": "Blog",
      "home.blog.all": "All articles →",
      "home.blog.read": "Read →",
      "home.blog.meta": "Article",
      "home.faq.eyebrow": "FAQ",
      "home.faq.h2": "Frequently asked questions",
      "home.cta.eyebrow": "Contact",
      "home.cta.h2": "Request a quote",
      "home.cta.lead": "Send us a facade photo, drawing or model list and we will confirm price, sizes and timing.",
      "products.count": "products",
      "products.eyebrow": "Catalog",
      "products.h1": "EPS facade decor catalog",
      "products.lead": "12 categories: from cornices to columns and facade panels. Each product page lists sizes.",
      "contact.eyebrow": "Get in touch",
      "contact.h1": "Contact",
      "contact.lead": "Send us a facade photo, drawing or model list and we will confirm price, sizes and timing.",
      "contact.phone": "Phone",
      "contact.email": "Email",
      "contact.address": "Address",
      "contact.hours": "Working hours",
      "contact.whatsapp": "WhatsApp",
      "contact.write": "Message us",
      "blog.eyebrow": "Articles",
      "blog.h1": "Blog: EPS facade decor",
      "blog.lead": "Tips on choosing, using and installing EPS facade decoration.",
      "prod.eyebrow": "Product",
      "prod.sizes": "Sizes",
      "prod.model": "Model",
      "prod.size": "Size",
      "prod.related": "Related products",
      "prod.desc": "Description & use",
      "cat.eyebrow": "Category",
      "cat.others": "Other categories",
      "cat.khis-panelebi": "Wood panels",
      "cat.inqeqciuri-panelebi": "4 cm textured facade panels",
      "cat.kutxis-qvebi": "Corner stones",
      "cat.fanjris-charchoebi": "Window frames",
      "cat.sartulis-karnizebi": "Floor cornices",
      "cat.ornamentuli-sartulis-karnizebi": "Ornamental floor cornices",
      "cat.fanjris-qveda-charchoebi": "Window sill frames",
      "cat.ornamentuli-gvirgvinebi": "Ornamental crowns",
      "cat.parapetebi": "Parapets & caps",
      "cat.svetebi": "Columns",
      "cat.kronshteinebi": "Brackets",
      "cat.chiris-filebi": "Ceiling tiles",
      "lang.label": "Language",
      "hours.value": "Monday – Saturday, 09:00 – 18:00",
      "street.value": "19 Akhalgazrdobis Avenue",
      "city.value": "Kutaisi, 4600"
    },
    ru: {
      "brand.name": "Термопласт",
      "brand.factory": "Завод",
      "nav.products": "Продукция",
      "nav.blog": "Блог",
      "nav.contact": "Контакты",
      "nav.menu": "Меню",
      "nav.main": "Главное меню",
      "footer.contact": "Контакты",
      "footer.products": "Продукция",
      "footer.site": "Сайт",
      "footer.home": "Главная",
      "footer.catalog": "Каталог",
      "footer.copy": "Декоративные фасадные элементы из EPS, Грузия.",
      "crumbs.home": "Главная",
      "crumbs.aria": "Навигация",
      "cta.price": "Запросить цену",
      "cta.request": "Запросить цену",
      "cta.catalog": "Смотреть каталог",
      "home.kicker": "Грузия · Производство EPS",
      "home.h1": "Декоративные элементы EPS для фасада",
      "home.lead": "Карнизы, колонны, панели, обрамления и кронштейны из EPS. Производство в Грузии, доставка по всей стране.",
      "home.meta.cats": "Категории",
      "home.meta.products": "Продукты",
      "home.meta.material": "Материал",
      "home.cat.eyebrow": "Каталог",
      "home.cat.h2": "Категории продукции",
      "home.cat.lead": "Выберите категорию, затем продукт — на странице продукта указаны доступные размеры.",
      "home.gal.eyebrow": "Портфолио",
      "home.gal.h2": "Примеры фасадов",
      "home.why.eyebrow": "Преимущества",
      "home.why.h2": "Почему EPS",
      "home.why.1.t": "Лёгкий",
      "home.why.1.p": "Элементы почти не нагружают фасад и их легко монтировать.",
      "home.why.2.t": "Быстрый монтаж",
      "home.why.2.p": "Крепление клеящим раствором и при необходимости дюбелями.",
      "home.why.3.t": "Много форм",
      "home.why.3.p": "Профили, колонны, угловые камни, кронштейны и орнаментальные элементы.",
      "home.why.4.t": "Местное производство",
      "home.why.4.p": "Размеры и сроки можно уточнить напрямую у производителя.",
      "home.order.eyebrow": "Заказ",
      "home.order.h2": "Как заказать",
      "home.order.1": "Пришлите фото фасада, чертёж или список нужных моделей.",
      "home.order.2": "Уточним размеры, количество и сроки.",
      "home.order.3": "Отправим цену.",
      "home.order.4": "После подтверждения изготовим и отправим заказ.",
      "home.blog.eyebrow": "Публикации",
      "home.blog.h2": "Блог",
      "home.blog.all": "Все статьи →",
      "home.blog.read": "Читать →",
      "home.blog.meta": "Статья",
      "home.faq.eyebrow": "Вопросы",
      "home.faq.h2": "Частые вопросы",
      "home.cta.eyebrow": "Контакты",
      "home.cta.h2": "Запросить цену",
      "home.cta.lead": "Пришлите фото фасада, чертёж или список моделей — уточним цену, размеры и сроки.",
      "products.count": "продуктов",
      "products.eyebrow": "Каталог",
      "products.h1": "Каталог фасадного декора EPS",
      "products.lead": "12 категорий: от карнизов до колонн и фасадных панелей. На каждой странице продукта — размеры.",
      "contact.eyebrow": "Свяжитесь с нами",
      "contact.h1": "Контакты",
      "contact.lead": "Пришлите фото фасада, чертёж или список моделей — уточним цену, размеры и сроки.",
      "contact.phone": "Телефон",
      "contact.email": "Эл. почта",
      "contact.address": "Адрес",
      "contact.hours": "Часы работы",
      "contact.whatsapp": "WhatsApp",
      "contact.write": "Написать",
      "blog.eyebrow": "Публикации",
      "blog.h1": "Блог: фасадный декор EPS",
      "blog.lead": "Советы по выбору, применению и монтажу фасадного декора EPS.",
      "prod.eyebrow": "Продукт",
      "prod.sizes": "Размеры",
      "prod.model": "Модель",
      "prod.size": "Размер",
      "prod.related": "Похожие продукты",
      "prod.desc": "Описание и применение",
      "cat.eyebrow": "Категория",
      "cat.others": "Другие категории",
      "cat.khis-panelebi": "Деревянные панели",
      "cat.inqeqciuri-panelebi": "Фактурные фасадные панели 4 см",
      "cat.kutxis-qvebi": "Угловые камни",
      "cat.fanjris-charchoebi": "Оконные обрамления",
      "cat.sartulis-karnizebi": "Карнизы между этажами",
      "cat.ornamentuli-sartulis-karnizebi": "Орнаментальные карнизы между этажами",
      "cat.fanjris-qveda-charchoebi": "Нижние оконные обрамления",
      "cat.ornamentuli-gvirgvinebi": "Орнаментальные короны",
      "cat.parapetebi": "Парапеты и крышки",
      "cat.svetebi": "Колонны",
      "cat.kronshteinebi": "Кронштейны",
      "cat.chiris-filebi": "Потолочная плитка",
      "lang.label": "Язык",
      "hours.value": "Понедельник – суббота, 09:00 – 18:00",
      "street.value": "пр. Ахалгазрдобы, N19",
      "city.value": "Кутаиси, 4600"
    }
  };

  var FAQ = {
    ka: [
      ["რა არის EPS ფასადის დეკორი?", "ეს არის გაფართოებული პოლისტირონისგან (EPS) დამზადებული მსუბუქი დეკორატიული ელემენტები შენობის ფასადისთვის: კარნიზები, სვეტები, ფანჯრის ჩარჩოები, კუთხის ქვები და პანელები."],
      ["რით განსხვავდება EPS დეკორი ბეტონის ან თაბაშირის დეკორისგან?", "EPS ელემენტები გაცილებით მსუბუქია, ამიტომ ფასადზე დამატებით დატვირთვას ნაკლებად ქმნის, მისი მონტაჟი კი უფრო სწრაფია."],
      ["როგორ მაგრდება EPS დეკორი ფასადზე?", "ელემენტები ფასადზე მაგრდება სპეციალური წებოვანი ხსნარით, საჭიროების შემთხვევაში დუბელებით. შემდეგ ზედაპირი იფარება დამცავი ფენით და იღებება."],
      ["შესაძლებელია თუ არა სხვა ზომის ან ფორმის ელემენტის შეკვეთა?", "დაგვიკავშირდით და გამოგვიგზავნეთ ესკიზი ან ზომები. გეტყვით, რა შეიძლება დამზადდეს."],
      ["როგორ გავიგო ფასი?", "ფასი დამოკიდებულია პროფილზე, ზომასა და რაოდენობაზე. გამოგვიგზავნეთ ფასადის ფოტო ან ნახაზი და გამოგიანგარიშებთ."],
      ["სად მდებარეობს თქვენი ქარხანა?", "ჩვენი ქარხანა მდებარეობს ქუთაისში: ახალგაზრდობის გამზირი N19, 4600. სამუშაო საათები: ორშაბათი – შაბათი, 09:00 – 18:00. ვიზიტამდე გთხოვთ დაგვირეკოთ ან მოგვწერეთ."]
    ],
    en: [
      ["What is EPS facade decor?", "Lightweight decorative facade elements made from expanded polystyrene (EPS): cornices, columns, window surrounds, quoins and panels."],
      ["How does EPS decor differ from concrete or plaster?", "EPS elements are much lighter, so they add less load to the facade and install faster."],
      ["How is EPS decor fixed to the facade?", "Elements are fixed with adhesive mortar and, if needed, anchors. Then the surface is coated with a protective layer and painted."],
      ["Can I order a custom size or shape?", "Contact us with a sketch or dimensions. We will tell you what can be made."],
      ["How do I get a price?", "Price depends on profile, size and quantity. Send a facade photo or drawing and we will calculate a quote."],
      ["Where is your factory?", "Our factory is in Kutaisi, 19 Akhalgazrdobis Avenue, 4600, Georgia. Working hours: Monday – Saturday, 09:00 – 18:00. Please call or message us before visiting."]
    ],
    ru: [
      ["Что такое фасадный декор EPS?", "Лёгкие декоративные элементы для фасада из вспененного полистирола (EPS): карнизы, колонны, обрамления окон, угловые камни и панели."],
      ["Чем EPS отличается от бетона или гипса?", "Элементы EPS намного легче, меньше нагружают фасад и монтируются быстрее."],
      ["Как крепится декор EPS на фасад?", "Крепление специальным клеящим раствором и при необходимости дюбелями. Затем поверхность покрывается защитным слоем и окрашивается."],
      ["Можно ли заказать другой размер или форму?", "Свяжитесь с нами и пришлите эскиз или размеры. Скажем, что можно изготовить."],
      ["Как узнать цену?", "Цена зависит от профиля, размера и количества. Пришлите фото или чертёж фасада — рассчитаем."],
      ["Где находится ваш завод?", "Наш завод находится в Кутаиси: пр. Ахалгазрдобы, N19, 4600, Грузия. Часы работы: понедельник – суббота, 09:00 – 18:00. Перед визитом, пожалуйста, позвоните или напишите нам."]
    ]
  };

  function detect() {
    try {
      var saved = localStorage.getItem(STORAGE_KEY);
      if (SUPPORTED.indexOf(saved) !== -1) return saved;
    } catch (e) {}
    var nav = (navigator.language || "ka").toLowerCase();
    if (nav.indexOf("ru") === 0) return "ru";
    if (nav.indexOf("en") === 0) return "en";
    return "ka";
  }

  function t(lang, key) {
    return (T[lang] && T[lang][key]) || (T.ka && T.ka[key]) || key;
  }

  // ---- Runtime translation of the remaining Georgian text (product, blog, UI) ----
  function has(o, k) {
    return Object.prototype.hasOwnProperty.call(o, k);
  }
  var XL_BRAND_KA = " | თერმოპლასტი";
  var XL_BRAND = { en: "Thermoplast", ru: "Термопласт" };
  var XL_PREF = {
    en: {
      "ხის პანელი": "Wood panel",
      "ფაქტურიანი პანელი": "Textured panel",
      "კუთხის ქვა": "Corner stone",
      "ფანჯრის ქვედა ჩარჩო": "Window sill frame",
      "ფანჯრის ჩარჩო": "Window frame",
      "სართულის კარნიზი": "Floor cornice",
      "ორნამენტული კარნიზი": "Ornamental cornice",
      "ორნამენტული გვირგვინი": "Ornamental crown",
      "პარაპეტი": "Parapet",
      "სვეტი": "Column",
      "კრონშტეინი": "Bracket",
      "ჭერის ფილა მოდელი": "Ceiling tile model"
    },
    ru: {
      "ხის პანელი": "Деревянная панель",
      "ფაქტურიანი პანელი": "Фактурная панель",
      "კუთხის ქვა": "Угловой камень",
      "ფანჯრის ქვედა ჩარჩო": "Нижняя рама окна",
      "ფანჯრის ჩარჩო": "Оконная рама",
      "სართულის კარნიზი": "Карниз этажа",
      "ორნამენტული კარნიზი": "Орнаментальный карниз",
      "ორნამენტული გვირგვინი": "Орнаментальный венчающий карниз",
      "პარაპეტი": "Парапет",
      "სვეტი": "Колонна",
      "კრონშტეინი": "Кронштейн",
      "ჭერის ფილა მოდელი": "Модель потолочной плиты"
    }
  };
  var XL_PRE_RE = new RegExp(
    "^(" +
      Object.keys(XL_PREF.en)
        .sort(function (a, b) { return b.length - a.length; })
        .join("|") +
      ") (\\d+)([\\s\\S]*)$"
  );
  var XL_POLY_RE = /^([\s\S]+?) პოლისტირონისგან \(EPS\): (\d+) პროდუქტი, ზომები და შეკვეთა საქართველოში\. ([\s\S]*)$/;
  var XL_MODEL_RE = /^მოდელი: (\d+) · კატეგორია:$/;
  var XL_DICT = {
    en: {
      ", მაგალითად:": ", for example:",
      "1. გაითვალისწინეთ შენობის მასშტაბი": "1. Consider the scale of the building",
      "1. ზედაპირის მომზადება": "1. Surface preparation",
      "2. ზომვა და მონიშვნა": "2. Measuring and marking",
      "2. შეარჩიეთ ერთიანი სტილი": "2. Choose one consistent style",
      "3. გაზომეთ ზუსტად": "3. Measure precisely",
      "3. დამაგრება": "3. Fixing",
      "4. მოგვაწოდეთ ფოტო": "4. Send us a photo",
      "4. ნაკერების შევსება": "4. Filling the joints",
      "5. დამცავი ფენა და შეღებვა": "5. Protective layer and painting",
      "EPS არის გაფართოებული პოლისტირონი – მსუბუქი მასალა, რომლისგანაც ამზადებენ ფასადის დეკორატიულ ელემენტებს: კარნიზებს, ფანჯრის საპირეებს, სვეტებს, კუთხის ქვებსა და პანელებს.": "EPS is expanded polystyrene – a lightweight material used to make decorative facade elements: cornices, window surrounds, columns, corner stones and panels.",
      "EPS დეკორის მონტაჟი: ძირითადი ეტაპები": "EPS decor installation: main stages",
      "EPS ფასადის დეკორი: კარნიზები, სვეტები, პანელები": "EPS facade decor: cornices, columns, panels",
      "EPS ფასადის დეკორი: რა მასალაა, სად გამოიყენება და რა უპირატესობები აქვს. მოკლე გზამკვლევი მშენებლებისა და სახლის მფლობელებისთვის.": "EPS facade decor: what the material is, where it is used and its advantages. A short guide for builders and homeowners.",
      "EPS ფასადის დეკორის კატალოგი – კარნიზები, სვეტები, პანელები": "EPS facade decor catalogue – cornices, columns, panels",
      "EPS ფასადის დეკორის სრული კატალოგი: კარნიზები, ფანჯრის ჩარჩოები, სვეტები, კუთხის ქვები, ფასადის პანელები, კრონშტეინები და სხვა.": "Full EPS facade decor catalogue: cornices, window frames, columns, corner stones, facade panels, brackets and more.",
      "· მასალა: EPS": "· Material: EPS",
      "ან": "or",
      "ახალგაზრდობის გამზირი N19, ქუთაისი, 4600": "19 Akhalgazrdoba Avenue, Kutaisi, 4600",
      "ბილიკი": "Breadcrumb",
      "ბლოგი": "Blog",
      "ბლოგი – EPS ფასადის დეკორის რჩევები": "Blog – EPS facade decor tips",
      "გაზომეთ ფანჯრის სიგანე და სიმაღლე, ასევე იმ ხაზების სიგრძე, სადაც კარნიზი გაივლის. ზუსტი ზომებით შეკვეთის დაზუსტება უფრო სწრაფია.": "Measure the window width and height, as well as the length of the lines where the cornice will run. Specifying the order with exact dimensions is faster.",
      "გამოქვეყნდა:": "Published:",
      "გვერდებზე.": "pages.",
      "გვერდი ვერ მოიძებნა": "Page not found",
      "გლუვი, ღარებიანი და კვადრატული სვეტები, კაპიტელითა და ბაზით": "Smooth, fluted and square columns, with capitals and bases",
      "და": "and",
      "დააზუსტეთ ელემენტების ადგილი, მონიშნეთ ხაზები დონის გამოყენებით და საჭიროების მიხედვით დაჭერით ელემენტები საჭირო სიგრძეზე.": "Determine the position of the elements, mark the lines with a level and cut the elements to the required length as needed.",
      "დაგვიკავშირდით": "Contact us",
      "დაგვიკავშირდით EPS ფასადის დეკორის შეკვეთისთვის: ტელეფონი, ელფოსტა, მისამართი და რუკა.": "Contact us to order EPS facade decor: phone, email, address and map.",
      "დაზუსტდება შეკვეთისას": "To be confirmed when ordering",
      "დამაგრების შემდეგ ზედაპირი იფარება დამცავი ფენით და იღებება ფასადისთვის განკუთვნილი საღებავით.": "After fixing, the surface is covered with a protective layer and painted with paint intended for facades.",
      "დეკორატიული კრონშტეინები კარნიზისა და ფასადის ელემენტის დასაყრდენად": "Decorative brackets to support cornices and facade elements",
      "დეკორატიული კრონშტეინები კარნიზისა და ფასადის ელემენტის დასაყრდენად.": "Decorative brackets to support cornices and facade elements.",
      "დეკორატიული კრონშტეინები კარნიზისა და ფასადის ელემენტის დასაყრდენად. EPS (გაფართოებული პოლისტირონი) მსუბუქია და ფასადზე სწრაფად მაგრდება. აირჩიეთ პროდუქტი ზომების სანახავად.": "Decorative brackets to support cornices and facade elements. EPS (expanded polystyrene) is lightweight and quick to fix to the facade. Choose a product to see sizes.",
      "დეკორატიული ჭერის ფილების მოდელები": "Decorative ceiling tile models",
      "EPS (გაფართოებული პოლისტირონი) მსუბუქია და ფასადზე სწრაფად მაგრდება": "EPS (expanded polystyrene) is lightweight and quick to fix to the facade",
      "აირჩიეთ პროდუქტი ზომების სანახავად": "Choose a product to see sizes",
      "დიდ და მაღალ შენობაზე უფრო ფართო, გამოკვეთილი პროფილები უკეთ გამოჩნდება, პატარა სახლზე კი ზომიერი პროფილები უფრო ჰარმონიულია. შეადარეთ მოდელების ზომები": "On a large, tall building, wider and more pronounced profiles look better, while on a small house moderate profiles are more harmonious. Compare the model sizes",
      "ელემენტებს შორის ნაკერები უნდა შეივსოს შესაბამისი მასალით.": "Joints between the elements must be filled with a suitable material.",
      "ელემენტი მაგრდება სპეციალური წებოვანი ხსნარით, საჭიროების შემთხვევაში დუბელებით. ფასადის პანელების მაგალითებს იხილავთ": "The element is fixed with a special adhesive mortar, with dowels if needed. See examples of facade panels",
      "ზომა: დაზუსტდება შეკვეთისას. სხვა ზომის საჭიროების შემთხვევაში დაგვიკავშირდით.": "Size: to be confirmed when ordering. For another size, contact us.",
      "ზომა: დაზუსტდება შეკვეთისას": "Size: to be confirmed when ordering",
      "შეკვეთა და მიწოდება საქართველოში": "Ordering and delivery in Georgia",
      "ზუსტი ტექნოლოგიისთვის დაიცავით წებოსა და დამცავი მასალის მწარმოებლის ინსტრუქცია. კითხვების შემთხვევაში": "For precise technology, follow the adhesive and protective material manufacturer's instructions. For questions,",
      "თანამედროვე საცხოვრებელი ფასადის არქიტექტურა": "Modern residential facade architecture",
      "თერმოპლასტი": "Thermoplast",
      "თუ არ იცით, რომელი მოდელი აირჩიოთ, გამოგვიგზავნეთ ფასადის ფოტო ან ნახაზი და გირჩევთ შესაფერის ვარიანტებს. იხილეთ": "If you are not sure which model to choose, send us a photo or drawing of the facade and we will recommend suitable options. See",
      "კარნიზისა და საპირის არჩევისას მთავარია, რომ ელემენტები შენობის ზომასა და სტილს შეესაბამებოდეს.": "When choosing a cornice and surround, the main thing is that the elements match the building's size and style.",
      "კარნიზისა და ფანჯრის საპირის არჩევა: პროპორცია, სტილი და ზომები. პრაქტიკული რჩევები ფასადის გაფორმებისთვის.": "Choosing a cornice and window surround: proportion, style and sizes. Practical tips for decorating the facade.",
      "კატალოგში": "in the catalogue",
      "კატეგორია:": "Category:",
      "კონტაქტი": "Contact",
      "კონტაქტი – თერმოპლასტი | EPS ფასადის დეკორი": "Contact – Thermoplast | EPS facade decor",
      "კრონშტეინები": "Brackets",
      "კრონშტეინები – EPS ფასადის დეკორი": "Brackets – EPS facade decor",
      "კუთხის ქვები": "Corner stones",
      "კუთხის ქვები – EPS ფასადის დეკორი": "Corner stones – EPS facade decor",
      "შენობის კუთხეების გასაფორმებელი ფაქტურიანი და ღარებიანი ელემენტები": "Textured and fluted elements for decorating building corners",
      "მთავარ გვერდზე": "to the home page",
      "მთავარი": "Home",
      "მოდელი 1": "Model 1",
      "მოთხოვნილი გვერდი ვერ მოიძებნა.": "The requested page was not found.",
      "მოკლე მიმოხილვა": "Short overview",
      "ორნამენტიანი გვირგვინის პროფილები შენობის ზედა ხაზისთვის": "Ornamental crown profiles for the top line of the building",
      "ორნამენტიანი სართულთაშორისი კარნიზები მეანდრის, რელიეფური წრეებისა და ღარების დეკორით": "Ornamental floor cornices with meander, relief circle and groove decoration",
      "ორნამენტული გვირგვინები": "Ornamental crowns",
      "ორნამენტული კარნიზების": "Ornamental cornices",
      "ორნამენტული სართულის კარნიზები": "Ornamental floor cornices",
      "ორშაბათი – შაბათი, 09:00 – 18:00": "Monday – Saturday, 09:00 – 18:00",
      "პარაპეტები და ქუდები": "Parapets and caps",
      "პარაპეტებისა და ქუდების დეკორატიული ელემენტები": "Decorative elements for parapets and caps",
      "პარაპეტები და ქუდები – EPS ფასადის დეკორი": "Parapets and caps – EPS facade decor",
      "პროდუქცია": "Products",
      "პროდუქციის სრული სია იხილეთ": "See the full product list",
      "რა არის EPS ფასადის დეკორი და სად გამოიყენება": "What is EPS facade decor and where is it used",
      "რას მივაქციოთ ყურადღება": "What to pay attention to",
      "როგორ ავირჩიოთ კარნიზი და ფანჯრის საპირე ფასადისთვის": "How to choose a cornice and window surround for the facade",
      "როგორ მაგრდება EPS დეკორი ფასადზე: ზედაპირის მომზადება, ზომვა, დამაგრება და დამცავი ფენა. ძირითადი ეტაპები.": "How EPS decor is fixed to the facade: surface preparation, measuring, fixing and protective layer. Main stages.",
      "რუკა: თერმოპლასტი": "Map: Thermoplast",
      "სად გამოიყენება": "Where it is used",
      "სართულთაშორისი და შენობის ზედა ხაზის დეკორატიული კარნიზები": "Decorative cornices between floors and along the top line of the building",
      "სართულის კარნიზები": "Floor cornices",
      "სართულის კარნიზების": "floor cornices",
      "გამოიყენება სართულთაშორის ზოლად ან შენობის ზედა ხაზზე": "Used as a band between floors or along the top line of the building",
      "სვეტები": "Columns",
      "გლუვი, ღარებიანი და კვადრატული სვეტები, კაპიტელითა და ბაზით.": "Smooth, fluted and square columns, with capitals and bases.",
      "სტატია": "Article",
      "სტატიები EPS ფასადის დეკორის არჩევის, გამოყენებისა და მონტაჟის შესახებ.": "Articles on choosing, using and installing EPS facade decor.",
      "ფანჯრის გარშემო დასამაგებელი დეკორატიული ჩარჩოს პროფილები": "Decorative frame profiles to fix around windows",
      "ფანჯრის ქვედა ჩარჩოები": "Window sill frames",
      "ფანჯრის ქვედა ხაზისა და ჩარჩოს გასაფორმებელი პროფილები": "Profiles for decorating the lower window line and frame",
      "ფანჯრის ჩარჩოები": "Window frames",
      "ფასადზე გამოყენებული კარნიზი, საპირე, კუთხის ქვა და სვეტი ერთმანეთს უნდა ერგებოდეს. მარტივი გლუვი პროფილები თანამედროვე ფასადს უხდება, ორნამენტული ელემენტები კი – კლასიკურს.": "The cornice, surround, corner stone and column used on the facade should match each other. Simple smooth profiles suit a modern facade, ornamental elements suit a classic one.",
      "ფასადის დეკორატიული ელემენტები პოლისტირონისგან (EPS): კარნიზები, სვეტები, კუთხის ქვები, ფასადის პანელები, კრონშტეინები. წარმოება საქართველოში.": "Decorative facade elements made of polystyrene (EPS): cornices, columns, corner stones, facade panels, brackets. Made in Georgia.",
      "ფასადის ზედაპირი უნდა იყოს სუფთა, მყარი და მტვრისგან გასუფთავებული.": "The facade surface must be clean, solid and free of dust.",
      "ფასისა და ხელმისაწვდომობის დასაზუსტებლად დაგვიკავშირდით.": "Contact us to clarify price and availability.",
      "ფაქტურიანი ფასადის პანელები (4 სმ)": "Textured facade panels (4 cm)",
      "გამოიყენება ფასადის ზედაპირის ფაქტურიანად გასაფორმებლად": "Used to give the facade surface a textured finish",
      "ქვემოთ აღწერილია EPS დეკორის მონტაჟის ზოგადი თანმიმდევრობა.": "The general sequence for installing EPS decor is described below.",
      "ღარებიანი სვეტი": "Fluted column",
      "შეიძლება ბმული შეცვლილია. გადადით": "The link may have changed. Go to",
      "ძირითადი უპირატესობები": "Main advantages",
      "გამოიყენება ჭერის დეკორატიულად გასაფორმებლად": "Used for decorative ceiling finishing",
      "ჭერის ფილები": "Ceiling tiles",
      "ჭერის ფილები – EPS ფასადის დეკორი": "Ceiling tiles – EPS facade decor",
      "ხის იმიტაციის დეკორატიული პანელები ფასადისთვის": "Decorative wood-look panels for the facade",
      "ხის პანელები": "Wood panels",
      "ხის პანელები – EPS ფასადის დეკორი": "Wood panels – EPS facade decor",
      "EPS დეკორს იყენებენ კერძო სახლების, საცხოვრებელი კორპუსებისა და კომერციული შენობების ფასადებზე, როგორც ახალი მშენებლობისას, ისე რეკონსტრუქციისას. მისით შესაძლებელია ფასადს კლასიკური ან თანამედროვე იერი მივცეთ.": "EPS decor is used on the facades of private houses, residential blocks and commercial buildings, both in new construction and in renovation. It can give a facade a classic or a modern look.",
      "EPS ელემენტი ფასადზე უნდა დამაგრდეს მომზადებულ, სუფთა და მყარ ზედაპირზე, შემდეგ კი დაიფაროს შესაბამისი დამცავი ფენით და შეიღებოს. ზუსტი მასალებისა და ტექნოლოგიის შესახებ გვკითხეთ ან იხილეთ მასალის მწარმოებლის ინსტრუქცია.": "The EPS element must be fixed to a prepared, clean and solid facade surface, then covered with a suitable protective layer and painted. For exact materials and technology, ask us or see the manufacturer's instructions.",
      "ელემენტები მსუბუქია, ამიტომ ფასადზე დამატებით დატვირთვას ნაკლებად ქმნის და მათი დამაგრება შედარებით სწრაფია. გარდა ამისა, ერთი მასალით შესაძლებელია ბევრი სხვადასხვა ფორმის დამზადება: მარტივი პროფილებიდან ორნამენტულ ელემენტებამდე.": "The elements are lightweight, so they add little extra load to the facade and are relatively quick to fix. In addition, one material allows many different shapes: from simple profiles to ornamental elements."
    },
    ru: {
      ", მაგალითად:": ", например:",
      "1. გაითვალისწინეთ შენობის მასშტაბი": "1. Учитывайте масштаб здания",
      "1. ზედაპირის მომზადება": "1. Подготовка поверхности",
      "2. ზომვა და მონიშვნა": "2. Обмер и разметка",
      "2. შეარჩიეთ ერთიანი სტილი": "2. Выберите единый стиль",
      "3. გაზომეთ ზუსტად": "3. Измеряйте точно",
      "3. დამაგრება": "3. Крепление",
      "4. მოგვაწოდეთ ფოტო": "4. Пришлите фото",
      "4. ნაკერების შევსება": "4. Заполнение швов",
      "5. დამცავი ფენა და შეღებვა": "5. Защитный слой и окраска",
      "EPS არის გაფართოებული პოლისტირონი – მსუბუქი მასალა, რომლისგანაც ამზადებენ ფასადის დეკორატიულ ელემენტებს: კარნიზებს, ფანჯრის საპირეებს, სვეტებს, კუთხის ქვებსა და პანელებს.": "EPS – это вспененный полистирол, лёгкий материал, из которого изготавливают декоративные элементы фасада: карнизы, обрамления окон, колонны, угловые камни и панели.",
      "EPS დეკორის მონტაჟი: ძირითადი ეტაპები": "Монтаж декора из EPS: основные этапы",
      "EPS ფასადის დეკორი: კარნიზები, სვეტები, პანელები": "Декор фасада из EPS: карнизы, колонны, панели",
      "EPS ფასადის დეკორი: რა მასალაა, სად გამოიყენება და რა უპირატესობები აქვს. მოკლე გზამკვლევი მშენებლებისა და სახლის მფლობელებისთვის.": "Декор фасада из EPS: что это за материал, где применяется и какие у него преимущества. Краткое руководство для строителей и владельцев домов.",
      "EPS ფასადის დეკორის კატალოგი – კარნიზები, სვეტები, პანელები": "Каталог декора фасадов из EPS – карнизы, колонны, панели",
      "EPS ფასადის დეკორის სრული კატალოგი: კარნიზები, ფანჯრის ჩარჩოები, სვეტები, კუთხის ქვები, ფასადის პანელები, კრონშტეინები და სხვა.": "Полный каталог декора фасадов из EPS: карнизы, оконные рамы, колонны, угловые камни, фасадные панели, кронштейны и другое.",
      "· მასალა: EPS": "· Материал: EPS",
      "ან": "или",
      "ახალგაზრდობის გამზირი N19, ქუთაისი, 4600": "пр. Ахалгазрдоба 19, Кутаиси, 4600",
      "ბილიკი": "Навигация",
      "ბლოგი": "Блог",
      "ბლოგი – EPS ფასადის დეკორის რჩევები": "Блог – советы по декору фасадов из EPS",
      "გაზომეთ ფანჯრის სიგანე და სიმაღლე, ასევე იმ ხაზების სიგრძე, სადაც კარნიზი გაივლის. ზუსტი ზომებით შეკვეთის დაზუსტება უფრო სწრაფია.": "Измерьте ширину и высоту окна, а также длину линий, по которым пройдёт карниз. Уточнить заказ с точными размерами быстрее.",
      "გამოქვეყნდა:": "Опубликовано:",
      "გვერდებზე.": "страницах.",
      "გვერდი ვერ მოიძებნა": "Страница не найдена",
      "გლუვი, ღარებიანი და კვადრატული სვეტები, კაპიტელითა და ბაზით": "Гладкие, каннелированные и квадратные колонны, с капителями и базами",
      "და": "и",
      "დააზუსტეთ ელემენტების ადგილი, მონიშნეთ ხაზები დონის გამოყენებით და საჭიროების მიხედვით დაჭერით ელემენტები საჭირო სიგრძეზე.": "Определите место элементов, разметьте линии уровнем и при необходимости обрежьте элементы до нужной длины.",
      "დაგვიკავშირდით": "Свяжитесь с нами",
      "დაგვიკავშირდით EPS ფასადის დეკორის შეკვეთისთვის: ტელეფონი, ელფოსტა, მისამართი და რუკა.": "Свяжитесь с нами для заказа декора фасада из EPS: телефон, эл. почта, адрес и карта.",
      "დაზუსტდება შეკვეთისას": "Уточняется при заказе",
      "დამაგრების შემდეგ ზედაპირი იფარება დამცავი ფენით და იღებება ფასადისთვის განკუთვნილი საღებავით.": "После крепления поверхность покрывается защитным слоем и окрашивается краской для фасадов.",
      "დეკორატიული კრონშტეინები კარნიზისა და ფასადის ელემენტის დასაყრდენად": "Декоративные кронштейны для поддержки карнизов и элементов фасада",
      "დეკორატიული კრონშტეინები კარნიზისა და ფასადის ელემენტის დასაყრდენად.": "Декоративные кронштейны для поддержки карнизов и элементов фасада.",
      "დეკორატიული კრონშტეინები კარნიზისა და ფასადის ელემენტის დასაყრდენად. EPS (გაფართოებული პოლისტირონი) მსუბუქია და ფასადზე სწრაფად მაგრდება. აირჩიეთ პროდუქტი ზომების სანახავად.": "Декоративные кронштейны для поддержки карнизов и элементов фасада. EPS (вспененный полистирол) лёгкий и быстро крепится к фасаду. Выберите изделие, чтобы увидеть размеры.",
      "დეკორატიული ჭერის ფილების მოდელები": "Модели декоративных потолочных плит",
      "EPS (გაფართოებული პოლისტირონი) მსუბუქია და ფასადზე სწრაფად მაგრდება": "EPS (вспененный полистирол) лёгкий и быстро крепится к фасаду",
      "აირჩიეთ პროდუქტი ზომების სანახავად": "Выберите изделие, чтобы увидеть размеры",
      "დიდ და მაღალ შენობაზე უფრო ფართო, გამოკვეთილი პროფილები უკეთ გამოჩნდება, პატარა სახლზე კი ზომიერი პროფილები უფრო ჰარმონიულია. შეადარეთ მოდელების ზომები": "На большом высоком здании лучше смотрятся более широкие и выразительные профили, а на небольшом доме более гармоничны умеренные. Сравните размеры моделей",
      "ელემენტებს შორის ნაკერები უნდა შეივსოს შესაბამისი მასალით.": "Швы между элементами нужно заполнить подходящим материалом.",
      "ელემენტი მაგრდება სპეციალური წებოვანი ხსნარით, საჭიროების შემთხვევაში დუბელებით. ფასადის პანელების მაგალითებს იხილავთ": "Элемент крепится специальным клеевым раствором, при необходимости — дюбелями. Примеры фасадных панелей смотрите",
      "ზომა: დაზუსტდება შეკვეთისას. სხვა ზომის საჭიროების შემთხვევაში დაგვიკავშირდით.": "Размер: уточняется при заказе. Для другого размера свяжитесь с нами.",
      "ზომა: დაზუსტდება შეკვეთისას": "Размер: уточняется при заказе",
      "შეკვეთა და მიწოდება საქართველოში": "Заказ и доставка по Грузии",
      "ზუსტი ტექნოლოგიისთვის დაიცავით წებოსა და დამცავი მასალის მწარმოებლის ინსტრუქცია. კითხვების შემთხვევაში": "Для точной технологии соблюдайте инструкцию производителя клея и защитного материала. По вопросам",
      "თანამედროვე საცხოვრებელი ფასადის არქიტექტურა": "Архитектура современного жилого фасада",
      "თერმოპლასტი": "Термопласт",
      "თუ არ იცით, რომელი მოდელი აირჩიოთ, გამოგვიგზავნეთ ფასადის ფოტო ან ნახაზი და გირჩევთ შესაფერის ვარიანტებს. იხილეთ": "Если не знаете, какую модель выбрать, пришлите фото или чертёж фасада, и мы подскажем подходящие варианты. См.",
      "კარნიზისა და საპირის არჩევისას მთავარია, რომ ელემენტები შენობის ზომასა და სტილს შეესაბამებოდეს.": "Выбирая карниз и обрамление, главное — чтобы элементы соответствовали размеру и стилю здания.",
      "კარნიზისა და ფანჯრის საპირის არჩევა: პროპორცია, სტილი და ზომები. პრაქტიკული რჩევები ფასადის გაფორმებისთვის.": "Выбор карниза и оконного обрамления: пропорции, стиль и размеры. Практические советы по оформлению фасада.",
      "კატალოგში": "в каталоге",
      "კატეგორია:": "Категория:",
      "კონტაქტი": "Контакты",
      "კონტაქტი – თერმოპლასტი | EPS ფასადის დეკორი": "Контакты – Термопласт | Декор фасадов из EPS",
      "კრონშტეინები": "Кронштейны",
      "კრონშტეინები – EPS ფასადის დეკორი": "Кронштейны – декор фасадов из EPS",
      "კუთხის ქვები": "Угловые камни",
      "კუთხის ქვები – EPS ფასადის დეკორი": "Угловые камни – декор фасадов из EPS",
      "შენობის კუთხეების გასაფორმებელი ფაქტურიანი და ღარებიანი ელემენტები": "Фактурные и каннелированные элементы для оформления углов здания",
      "მთავარ გვერდზე": "на главную страницу",
      "მთავარი": "Главная",
      "მოდელი 1": "Модель 1",
      "მოთხოვნილი გვერდი ვერ მოიძებნა.": "Запрошенная страница не найдена.",
      "მოკლე მიმოხილვა": "Краткий обзор",
      "ორნამენტიანი გვირგვინის პროფილები შენობის ზედა ხაზისთვის": "Орнаментальные профили венчающего карниза для верхней линии здания",
      "ორნამენტიანი სართულთაშორისი კარნიზები მეანდრის, რელიეფური წრეებისა და ღარების დეკორით": "Орнаментальные межэтажные карнизы с декором из меандра, рельефных кругов и канавок",
      "ორნამენტული გვირგვინები": "Орнаментальные венчающие карнизы",
      "ორნამენტული კარნიზების": "Орнаментальных карнизов",
      "ორნამენტული სართულის კარნიზები": "Орнаментальные межэтажные карнизы",
      "ორშაბათი – შაბათი, 09:00 – 18:00": "Понедельник – суббота, 09:00 – 18:00",
      "პარაპეტები და ქუდები": "Парапеты и колпаки",
      "პარაპეტებისა და ქუდების დეკორატიული ელემენტები": "Декоративные элементы парапетов и колпаков",
      "პარაპეტები და ქუდები – EPS ფასადის დეკორი": "Парапеты и колпаки – декор фасадов из EPS",
      "პროდუქცია": "Продукция",
      "პროდუქციის სრული სია იხილეთ": "Полный список продукции смотрите",
      "რა არის EPS ფასადის დეკორი და სად გამოიყენება": "Что такое декор фасадов из EPS и где он применяется",
      "რას მივაქციოთ ყურადღება": "На что обратить внимание",
      "როგორ ავირჩიოთ კარნიზი და ფანჯრის საპირე ფასადისთვის": "Как выбрать карниз и оконное обрамление для фасада",
      "როგორ მაგრდება EPS დეკორი ფასადზე: ზედაპირის მომზადება, ზომვა, დამაგრება და დამცავი ფენა. ძირითადი ეტაპები.": "Как крепится декор из EPS к фасаду: подготовка поверхности, обмер, крепление и защитный слой. Основные этапы.",
      "რუკა: თერმოპლასტი": "Карта: Термопласт",
      "სად გამოიყენება": "Где применяется",
      "სართულთაშორისი და შენობის ზედა ხაზის დეკორატიული კარნიზები": "Декоративные карнизы между этажами и по верхней линии здания",
      "სართულის კარნიზები": "Карнизы этажей",
      "სართულის კარნიზების": "карнизов этажей",
      "გამოიყენება სართულთაშორის ზოლად ან შენობის ზედა ხაზზე": "Применяется как полоса между этажами или по верхней линии здания",
      "სვეტები": "Колонны",
      "გლუვი, ღარებიანი და კვადრატული სვეტები, კაპიტელითა და ბაზით.": "Гладкие, каннелированные и квадратные колонны, с капителями и базами.",
      "სტატია": "Статья",
      "სტატიები EPS ფასადის დეკორის არჩევის, გამოყენებისა და მონტაჟის შესახებ.": "Статьи о выборе, применении и монтаже декора фасадов из EPS.",
      "ფანჯრის გარშემო დასამაგებელი დეკორატიული ჩარჩოს პროფილები": "Декоративные профили рамок для установки вокруг окон",
      "ფანჯრის ქვედა ჩარჩოები": "Нижние рамы окон",
      "ფანჯრის ქვედა ხაზისა და ჩარჩოს გასაფორმებელი პროფილები": "Профили для оформления нижней линии и рамы окна",
      "ფანჯრის ჩარჩოები": "Оконные рамы",
      "ფასადზე გამოყენებული კარნიზი, საპირე, კუთხის ქვა და სვეტი ერთმანეთს უნდა ერგებოდეს. მარტივი გლუვი პროფილები თანამედროვე ფასადს უხდება, ორნამენტული ელემენტები კი – კლასიკურს.": "Карниз, обрамление, угловой камень и колонна на фасаде должны сочетаться между собой. Простые гладкие профили подходят современному фасаду, орнаментальные элементы — классическому.",
      "ფასადის დეკორატიული ელემენტები პოლისტირონისგან (EPS): კარნიზები, სვეტები, კუთხის ქვები, ფასადის პანელები, კრონშტეინები. წარმოება საქართველოში.": "Декоративные элементы фасада из полистирола (EPS): карнизы, колонны, угловые камни, фасадные панели, кронштейны. Производство в Грузии.",
      "ფასადის ზედაპირი უნდა იყოს სუფთა, მყარი და მტვრისგან გასუფთავებული.": "Поверхность фасада должна быть чистой, прочной и очищенной от пыли.",
      "ფასისა და ხელმისაწვდომობის დასაზუსტებლად დაგვიკავშირდით.": "Свяжитесь с нами, чтобы уточнить цену и наличие.",
      "ფაქტურიანი ფასადის პანელები (4 სმ)": "Фактурные фасадные панели (4 см)",
      "გამოიყენება ფასადის ზედაპირის ფაქტურიანად გასაფორმებლად": "Применяется для придания поверхности фасада фактурной отделки",
      "ქვემოთ აღწერილია EPS დეკორის მონტაჟის ზოგადი თანმიმდევრობა.": "Ниже описана общая последовательность монтажа декора из EPS.",
      "ღარებიანი სვეტი": "Колонна с каннелюрами",
      "შეიძლება ბმული შეცვლილია. გადადით": "Возможно, ссылка изменилась. Перейдите",
      "ძირითადი უპირატესობები": "Основные преимущества",
      "გამოიყენება ჭერის დეკორატიულად გასაფორმებლად": "Применяется для декоративной отделки потолка",
      "ჭერის ფილები": "Потолочные плиты",
      "ჭერის ფილები – EPS ფასადის დეკორი": "Потолочные плиты – декор фасадов из EPS",
      "ხის იმიტაციის დეკორატიული პანელები ფასადისთვის": "Декоративные панели под дерево для фасада",
      "ხის პანელები": "Деревянные панели",
      "ხის პანელები – EPS ფასადის დეკორი": "Деревянные панели – декор фасадов из EPS",
      "EPS დეკორს იყენებენ კერძო სახლების, საცხოვრებელი კორპუსებისა და კომერციული შენობების ფასადებზე, როგორც ახალი მშენებლობისას, ისე რეკონსტრუქციისას. მისით შესაძლებელია ფასადს კლასიკური ან თანამედროვე იერი მივცეთ.": "Декор из EPS используют на фасадах частных домов, жилых корпусов и коммерческих зданий как в новом строительстве, так и при реконструкции. С его помощью фасаду можно придать классический или современный облик.",
      "EPS ელემენტი ფასადზე უნდა დამაგრდეს მომზადებულ, სუფთა და მყარ ზედაპირზე, შემდეგ კი დაიფაროს შესაბამისი დამცავი ფენით და შეიღებოს. ზუსტი მასალებისა და ტექნოლოგიის შესახებ გვკითხეთ ან იხილეთ მასალის მწარმოებლის ინსტრუქცია.": "Элемент из EPS нужно крепить к подготовленной, чистой и прочной поверхности фасада, затем покрыть подходящим защитным слоем и окрасить. Точные материалы и технологию уточняйте у нас или смотрите инструкцию производителя.",
      "ელემენტები მსუბუქია, ამიტომ ფასადზე დამატებით დატვირთვას ნაკლებად ქმნის და მათი დამაგრება შედარებით სწრაფია. გარდა ამისა, ერთი მასალით შესაძლებელია ბევრი სხვადასხვა ფორმის დამზადება: მარტივი პროფილებიდან ორნამენტულ ელემენტებამდე.": "Элементы лёгкие, поэтому почти не создают дополнительной нагрузки на фасад, и их относительно быстро крепить. Кроме того, из одного материала можно изготавливать множество форм: от простых профилей до орнаментальных элементов."
    }
  };

  function xl(t, lang) {
    var D = XL_DICT[lang];
    if (has(D, t)) return D[t];
    var n = t.length;
    if (n > 1 && t.charAt(n - 1) === "." && has(D, t.slice(0, -1))) return D[t.slice(0, -1)] + ".";
    if (n > XL_BRAND_KA.length && t.slice(n - XL_BRAND_KA.length) === XL_BRAND_KA) {
      return xl(t.slice(0, n - XL_BRAND_KA.length), lang) + " | " + XL_BRAND[lang];
    }
    var m = t.match(XL_PRE_RE);
    if (m) {
      var pre = XL_PREF[lang][m[1]] + " " + m[2];
      var rest = m[3];
      if (!rest) return pre;
      if (rest.indexOf(" – ") === 0) return pre + " – " + xl(rest.slice(3), lang);
      var lead = rest.match(/^[:.]\s*/);
      if (lead) return pre + lead[0] + xl(rest.slice(lead[0].length), lang);
      return t;
    }
    var p = t.match(XL_POLY_RE);
    if (p) {
      var head = lang === "ru"
        ? xl(p[1], lang) + " из полистирола (EPS): " + p[2] + " товаров, размеры и заказ в Грузии. "
        : xl(p[1], lang) + " made of polystyrene (EPS): " + p[2] + " products, sizes and ordering in Georgia. ";
      return head + xl(p[3], lang);
    }
    var tt = t.match(/^([\s\S]+?) – EPS ფასადის დეკორი$/);
    if (tt) return xl(tt[1], lang) + (lang === "ru" ? " – декор фасадов из EPS" : " – EPS facade decor");
    var mm = t.match(XL_MODEL_RE);
    if (mm) return (lang === "ru" ? "Модель: " : "Model: ") + mm[1] + (lang === "ru" ? " · Категория:" : " · Category:");
    if (t.indexOf(". ") > -1) {
      return t.split(". ").map(function (s) { return xl(s, lang); }).join(". ");
    }
    return t;
  }

  function xlat(s, lang) {
    var m = String(s).match(/^(\s*)([\s\S]*?)(\s*)$/);
    return m[1] + xl(m[2], lang) + m[3];
  }

  var XL_TEXT_ORIG = typeof WeakMap !== "undefined" ? new WeakMap() : null;
  var XL_ATTR_ORIG = typeof WeakMap !== "undefined" ? new WeakMap() : null;
  var XL_TITLE_ORIG = null;

  function translateDom(lang) {
    if (!XL_TEXT_ORIG || !document.body) return;
    var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null, false);
    var nodes = [];
    var node;
    while ((node = walker.nextNode())) {
      var pn = node.parentNode ? node.parentNode.nodeName : "";
      if (pn === "SCRIPT" || pn === "STYLE" || pn === "NOSCRIPT" || pn === "TEXTAREA") continue;
      nodes.push(node);
    }
    nodes.forEach(function (n) {
      var orig = XL_TEXT_ORIG.get(n);
      if (orig === undefined) {
        orig = n.nodeValue;
        XL_TEXT_ORIG.set(n, orig);
      }
      var next = lang === "ka" ? orig : xlat(orig, lang);
      if (n.nodeValue !== next) n.nodeValue = next;
    });

    document.querySelectorAll("[alt],[title],[aria-label],meta[name='description']").forEach(function (el) {
      if (el.hasAttribute("data-i18n-attr")) return;
      var names = el.nodeName === "META" ? ["content"] : ["alt", "title", "aria-label"];
      var rec = XL_ATTR_ORIG.get(el) || {};
      names.forEach(function (a) {
        if (!el.hasAttribute(a)) return;
        if (!has(rec, a)) rec[a] = el.getAttribute(a);
        var v = lang === "ka" ? rec[a] : xlat(rec[a], lang);
        if (el.getAttribute(a) !== v) el.setAttribute(a, v);
      });
      XL_ATTR_ORIG.set(el, rec);
    });

    if (XL_TITLE_ORIG === null) XL_TITLE_ORIG = document.title;
    var title = lang === "ka" ? XL_TITLE_ORIG : xlat(XL_TITLE_ORIG, lang);
    if (document.title !== title) document.title = title;
  }

  function apply(lang) {
    if (SUPPORTED.indexOf(lang) === -1) lang = "ka";
    document.documentElement.lang = lang === "ka" ? "ka" : lang;
    document.documentElement.setAttribute("data-lang", lang);

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      var val = t(lang, key);
      if (el.getAttribute("data-i18n-attr")) {
        el.setAttribute(el.getAttribute("data-i18n-attr"), val);
      } else {
        el.textContent = val;
      }
    });

    document.querySelectorAll("[data-i18n-html]").forEach(function (el) {
      el.innerHTML = t(lang, el.getAttribute("data-i18n-html"));
    });

    // FAQ translation
    var faqItems = document.querySelectorAll(".faq-list details");
    var faq = FAQ[lang] || FAQ.ka;
    faqItems.forEach(function (d, i) {
      if (!faq[i]) return;
      var s = d.querySelector("summary");
      var p = d.querySelector("p");
      if (s) s.textContent = faq[i][0];
      if (p) p.textContent = faq[i][1];
    });

    // Localized address / hours when present
    document.querySelectorAll("[data-i18n-hours]").forEach(function (el) {
      el.textContent = lang === "ka" ? el.getAttribute("data-ka") || el.textContent : t(lang, "hours.value");
    });
    document.querySelectorAll("[data-i18n-street]").forEach(function (el) {
      if (lang === "ka") {
        el.textContent = el.getAttribute("data-ka") || el.textContent;
      } else {
        el.textContent = t(lang, "street.value") + ", " + t(lang, "city.value");
      }
    });

    document.querySelectorAll(".lang-switch [data-lang]").forEach(function (btn) {
      var on = btn.getAttribute("data-lang") === lang;
      btn.classList.toggle("is-active", on);
      btn.setAttribute("aria-pressed", on ? "true" : "false");
    });

    document.querySelectorAll(".brand-logo[data-logo]").forEach(function (img) {
      var src = "/img/" + img.getAttribute("data-logo") + (lang === "ka" ? "" : "-" + lang) + ".png";
      if (img.getAttribute("src") !== src) img.setAttribute("src", src);
    });

    try {
      translateDom(lang);
    } catch (e) {}

    try {
      localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) {}
  }

  function init() {
    var lang = detect();
    apply(lang);
    document.querySelectorAll(".lang-switch [data-lang]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        apply(btn.getAttribute("data-lang"));
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  window.EPS_I18N = { apply: apply, t: t, detect: detect };
})();
