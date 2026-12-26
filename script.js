const STUBS = "1_zahotovky_umbrello/";
const WORK = "2_robochyi_kod/";
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/";

const FILES = ["Person.py", "Guest.py", "Admin.py", "Booking.py", "Table.py", "MenuItem.py", "Review.py",
  "MailService.py", "database.py", "cafe_daria.sql", "main.py", "test_cafe.py"];

const LABS = [
  { name: "Діаграма випадків використання", about: "Хто користується системою і що може робити.",
    files: ["Guest.py", "Admin.py"], test: "test_admin_must_sign_in",
    info: "без входу адміністратор не може розглядати бронювання, це зв'язок include" },
  { name: "Діаграма класів", about: "Класи системи, їхні дані, операції та зв'язки.",
    files: ["Admin.py", "Person.py", "Guest.py", "Review.py"], test: "test_wrong_price_and_rating",
    info: "ціна не може бути від'ємною, а оцінка має бути від 1 до 5" },
  { name: "Діаграма послідовності", about: "У якому порядку об'єкти надсилають повідомлення під час бронювання.",
    files: ["Table.py", "Booking.py"], test: "test_confirm_sends_mail",
    info: "адміністратор підтвердив бронювання, і гостю прийшов лист" },
  { name: "Діаграма співпраці", about: "Ті самі повідомлення, але видно, хто з ким пов'язаний.",
    files: ["MailService.py", "Booking.py"], test: "test_confirm_sends_mail",
    info: "той самий процес, що в роботі №3: підтвердження і лист гостю" },
  { name: "Діаграма станів", about: "Як змінюється статус бронювання.",
    files: ["Booking.py"], test: "test_finished_booking_does_not_change",
    info: "завершене бронювання вже не можна скасувати" },
  { name: "Діаграма діяльності", about: "Весь процес бронювання з перевіркою місць і рішенням адміністратора.",
    files: ["Table.py", "Booking.py"], test: "test_busy_table_is_rejected",
    info: "столик зайнятий, тому бронювання відхилене. Заміни hours=2 на hours=1, і тест впаде" },
  { name: "Діаграма компонентів", about: "З яких частин складається система і що від чого залежить.",
    files: ["MenuItem.py", "main.py"], test: "test_order_total",
    info: "сума замовлення рахується за цінами з меню" },
  { name: "Діаграма сутностей", about: "Таблиці бази даних і зв'язки між ними.",
    files: ["cafe_daria.sql", "database.py"], test: "test_database",
    info: "бронювання зберігається в базу, а гостя, якого немає, база не приймає" },
];

const $ = id => document.getElementById(id);
const original = {};  // код з репозиторію
const work = {};      // код зі змінами на сторінці
const stubs = {};
let lab = 0;
let file = "";
let python = null;

async function load(path) {
  const answer = await fetch(path, { cache: "no-cache" });
  if (!answer.ok) throw new Error("Не вдалося відкрити " + path);
  return (await answer.text()).replace(/\r/g, "");
}

function paint(text, name) {
  const safe = text.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const words = name.endsWith(".sql")
    ? "CREATE|TABLE|INTEGER|VARCHAR|DECIMAL|BOOLEAN|DATETIME|PRIMARY|KEY|AUTOINCREMENT|NOT|NULL|UNIQUE|CHECK|DEFAULT|REFERENCES|BETWEEN|AND"
    : "from|import|class|def|return|if|elif|else|for|in|not|and|or|is|raise|try|except|with|as|pass|None|True|False|self|lambda";
  const parts = new RegExp(`("""[\\s\\S]*?"""|"[^"\\n]*"|'[^'\\n]*')|(#.*)|\\b(${words})\\b|\\b(\\d[\\d_]*)\\b`, "g");
  return safe.replace(parts, (all, s, c, k) => `<span class="${s ? "s" : c ? "c" : k ? "k" : "n"}">${all}</span>`) + "\n";
}

function showFile(name) {
  file = name;
  document.querySelectorAll("#files button").forEach(b => b.classList.toggle("on", b.textContent === name));
  $("stub").innerHTML = stubs[name] ? paint(stubs[name], name)
    : "Для цього файлу заготовки немає:\nмайстер створив код тільки для класів.";
  $("code").value = work[name];
  $("view").innerHTML = paint(work[name], name);
  document.querySelectorAll(".code").forEach(box => box.scrollTo(0, 0));
  checkReset();
}

function showLab(number) {
  lab = number;
  const item = LABS[number];
  document.querySelectorAll("#nav button").forEach((b, i) => {
    b.classList.toggle("on", i === number);
    b.setAttribute("aria-current", i === number);
  });
  $("title").textContent = `№${number + 1}. ${item.name}`;
  $("about").textContent = item.about;
  $("img").src = $("imgLink").href = `diagramy/LR${number + 1}.png`;
  $("img").alt = item.name;
  $("testInfo").textContent = `Тест ${item.test}: ${item.info}.`;
  $("files").replaceChildren(...item.files.map(name => {
    const b = document.createElement("button");
    b.textContent = name;
    b.onclick = () => showFile(name);
    return b;
  }));
  showFile(item.files[0]);
  if (python) print("Натисни кнопку, щоб запустити код.");
  history.replaceState(null, "", "#" + (number + 1));
}

function checkReset() {
  $("reset").hidden = FILES.every(name => work[name] === original[name]);
}

function print(text, state = "") {
  $("out").textContent = text;
  $("out").className = state;
}

async function getPython() {
  if (python) return python;
  if (!window.loadPyodide) {
    await new Promise((ok, bad) => {
      const s = document.createElement("script");
      s.src = PYODIDE + "pyodide.js";
      s.onload = ok;
      s.onerror = () => bad(new Error("Не вдалося завантажити Python, перевір інтернет"));
      document.head.append(s);
    });
  }
  const py = await loadPyodide({ indexURL: PYODIDE });
  await py.loadPackage(["sqlite3", "hashlib"]);
  py.runPython(`
import contextlib, io, os, runpy, sys, traceback, unittest
sys.dont_write_bytecode = True
os.makedirs("/cafe", exist_ok=True)
os.chdir("/cafe")
sys.path.insert(0, "/cafe")

def run(what):
    # забути старі модулі, щоб узявся змінений код
    for name in list(sys.modules):
        if (getattr(sys.modules[name], "__file__", None) or "").startswith("/cafe"):
            del sys.modules[name]
    out = io.StringIO()
    good = True
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            if what == "main.py":
                runpy.run_path("main.py", run_name="__main__")
            else:
                suite = unittest.defaultTestLoader.loadTestsFromName(what)
                good = unittest.TextTestRunner(stream=out, verbosity=2).run(suite).wasSuccessful()
        except BaseException:
            traceback.print_exc()
            good = False
    return [good, out.getvalue()]
`);
  python = py;
  return py;
}

async function start(what, command) {
  const buttons = document.querySelectorAll(".buttons button");
  buttons.forEach(b => b.disabled = true);
  print(python ? "Запускаю..." : "Завантажую Python, це кілька секунд...");
  try {
    const py = await getPython();
    for (const name of FILES) py.FS.writeFile("/cafe/" + name, work[name]);
    const run = py.globals.get("run");
    const result = run(what);
    const [good, text] = result.toJs();
    result.destroy();
    run.destroy();
    print(`$ ${command}\n\n${text}`, good ? "ok" : "bad");
  } catch (error) {
    print("Помилка: " + error.message, "bad");
  }
  buttons.forEach(b => b.disabled = false);
}

$("code").addEventListener("input", () => {
  work[file] = $("code").value;
  $("view").innerHTML = paint(work[file], file);
  checkReset();
});
$("test").onclick = () => {
  const name = "test_cafe.CafeTest." + LABS[lab].test;
  start(name, "python -m unittest -v " + name);
};
$("all").onclick = () => start("test_cafe", "python -m unittest -v");
$("mainpy").onclick = () => start("main.py", "python main.py");
$("reset").onclick = () => {
  Object.assign(work, original);
  showFile(file);
  print("Код повернувся до того, що в репозиторії.");
};

async function init() {
  const noStub = ["database.py", "cafe_daria.sql", "main.py", "test_cafe.py"];
  await Promise.all(FILES.map(async name => {
    work[name] = original[name] = await load(WORK + name);
    if (!noStub.includes(name)) stubs[name] = await load(STUBS + name);
  }));
  $("nav").append(...LABS.map((item, i) => {
    const b = document.createElement("button");
    b.textContent = "ЛР " + (i + 1);
    b.title = item.name;
    b.onclick = () => showLab(i);
    return b;
  }));
  const number = parseInt(location.hash.slice(1), 10);
  showLab(number >= 1 && number <= LABS.length ? number - 1 : 0);
}
init().catch(error => print("Помилка: " + error.message, "bad"));
