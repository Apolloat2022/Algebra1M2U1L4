// Module 3 Topic 2 class days and file names, shared by index.html (students) and teacher.html.
// Add a day or a classwork page here once and both pages pick it up.
window.T2 = (() => {
  const M = "Module%203%20topic%202/";
  // every online page comes in three versions: Module 3 topic 2/<name>.html, IEP/<name>-IEP.html, Section 504/<name>-504.html
  const DIR = { gen: [M, ""], iep: ["IEP/", "-IEP"], "504": ["Section%20504/", "-504"] };
  const TITLE = ["", "Using Graphing to Solve Systems", "Using Substitution", "Using Linear Combinations",
    "Graphing Inequalities in Two Variables", "Systems of Linear Inequalities"];
  const STEM = ["", "m3t2-lesson1-graphing-systems", "m3t2-lesson2-substitution", "m3t2-lesson3-linear-combinations",
    "m3t2-lesson4-graphing-inequalities", "m3t2-lesson5-systems-of-inequalities"];
  const ANCHOR = ["", ["Solve a System by Graphing", "How Many Solutions?"], ["Substitution Method", "Substitution: Read the Result"],
    ["Linear Combinations", "Multiply First, Then Add"], ["Graph a Linear Inequality", "Solid or Dashed? Which Side?"],
    ["Systems of Linear Inequalities", "Is It a Solution?"]];
  // L = lesson, k = day of that lesson, s = slide in the daily agendas deck, cw = has an online classwork page
  const DAYS = [
    { d: "2026-11-30", L: 1, k: 1, s: 2 }, { d: "2026-12-01", L: 1, k: 2, s: 3 },
    { d: "2026-12-02", L: 2, k: 1, s: 4, cw: true }, { d: "2026-12-03", L: 2, k: 2, s: 5 },
    { d: "2026-12-07", L: 3, k: 1, s: 6 }, { d: "2026-12-08", L: 3, k: 2, s: 7 }, { d: "2026-12-09", L: 3, k: 3, s: 8 },
    { d: "2026-12-10", what: "Topic 2 Skills Practice", chip: "Practice", s: 9 },
    { d: "2026-12-14", what: "Semester Review", chip: "Review", s: 10, sem: true },
    { d: "2026-12-15", what: "Semester Exam", chip: "Exam", big: true },
    { d: "2026-12-16", what: "Reteach & Remediate", chip: "Reteach" },
    { d: "2026-12-17", what: "Semester Retakes", chip: "Retakes" },
    { d: "2026-12-21", end: "2026-12-31", what: "Winter Break", chip: "Break ❄️", brk: true },
    { d: "2027-01-04", L: 4, k: 1, s: 11 }, { d: "2027-01-05", L: 4, k: 2, s: 12 },
    { d: "2027-01-06", L: 5, k: 1, s: 13 }, { d: "2027-01-07", L: 5, k: 2, s: 14 }, { d: "2027-01-11", L: 5, k: 3, s: 15 },
    { d: "2027-01-12", what: "Topic 2 Review", chip: "Review", s: 16, rev: true },
    { d: "2027-01-13", what: "Topic 2 Test", chip: "Test", s: 17, big: true },
    { d: "2027-01-14", what: "Topic 2 Retakes", chip: "Retakes", s: 18 },
  ];
  // online homework, 2 a week: [Monday of the week, label, first number]
  const HW = [["2026-11-30", "Week of Nov 30", 1], ["2026-12-07", "Week of Dec 7", 3], ["2027-01-04", "Week of Jan 4", 5]];

  const date = s => new Date(s + "T00:00:00");
  const monday = s => { const t = date(s); t.setDate(t.getDate() - (t.getDay() + 6) % 7); return +t; };
  const short = s => date(s).toLocaleDateString("en-US", { weekday: "short", month: "numeric", day: "numeric" }).replace(",", "");
  const long = s => date(s).toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric" });
  const tag = s => { const t = date(s); return t.toLocaleDateString("en-US", { weekday: "short" }) + "-" + s.slice(5, 7) + "-" + s.slice(8, 10); };  // Wed-12-02
  const today = () => { const t = new Date(); t.setHours(0, 0, 0, 0); return t; };
  // index of today's class, or the next one (the last day once the topic is over)
  const current = () => { const t = today(), i = DAYS.findIndex(x => date(x.end || x.d) >= t); return i < 0 ? DAYS.length - 1 : i; };

  // links for one version ("gen" | "iep" | "504")
  const files = v => {
    const [dir, sx] = DIR[v], pdf = { gen: "", iep: "-IEP", "504": "-504" }[v];
    const page = name => dir + name + sx + ".html";
    return {
      page,
      deck: L => page(STEM[L]), pptx: L => dir + STEM[L] + sx + ".pptx",
      answers: L => `${M}M3T2-L${L}-Lesson-with-answers.pptx`,
      agenda: s => `${M}m3t2-agendas.html${s ? "#s" + s : ""}`,
      bell: x => page(`m3t2-lesson${x.L}-bellwork-day${x.k}`),
      exit: x => page(`m3t2-lesson${x.L}-exit-day${x.k}`),
      cw: x => x.cw ? page(`m3t2-lesson${x.L}-classwork-day${x.k}`) : "",
      bellPdf: (x, key) => `${M}BELL%20WORK/${tag(x.d)}/M3T2-Bell-Work-${tag(x.d)}${pdf}${key ? "-ANSWER-KEY" : ""}.pdf`,
      exitPdf: (x, key) => `${M}EXIT%20TICKET/${tag(x.d)}/M3T2-Exit-Ticket-${tag(x.d)}${pdf}${key ? "-ANSWER-KEY" : ""}.pdf`,
      hw: n => page(`m3t2-homework-${n}`),
      anchor: (L, j) => `${M}ANCHOR%20CHARTS/M3T2-L${L}-Anchor-${j}.jpg`,
    };
  };
  return { DIR, TITLE, STEM, ANCHOR, DAYS, HW, date, monday, short, long, tag, today, current, files };
})();
