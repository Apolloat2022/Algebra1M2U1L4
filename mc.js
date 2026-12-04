// Multiple-choice engine shared by the bell work, homework and quiz pages.
// Each page sets window.MC = {mode: "homework" | "quiz" | "practice", questions: [{q, choices, why, se?, extra?, letters?}]};
// `hint` is an optional tip (default: a Desmos tip picked from the question). `extra` is optional HTML (such as a data table) shown under the question; `letters` (such as "FGHJ") replaces "ABCD".
// "practice" = classwork: each pick is checked right away with the explanation; no name box, no score, nothing sent.
// The first choice is always the correct one; choices are shuffled on screen.
// Math goes inside [[ ]] and gets the math font, with every letter (always a variable) italic.
// Optional `accom` (IEP / 504 pages): {keep: [question indices], choices: n (drop trailing distractors),
// readAloud: true (a speech button on each question), add: [fields merged into question i, such as extra or why]}.
(function () {
  document.querySelector(".wrap").insertAdjacentHTML("afterbegin", '<a class="home" href="../index.html">← Home</a>');
  const { mode, accom = {} } = window.MC;
  const practice = mode === "practice";
  const all = window.MC.questions.map((item, i) => ({ ...item, ...(accom.add || [])[i] }));
  const questions = (accom.keep ? accom.keep.map(i => all[i]) : all)
    .map(item => accom.choices ? { ...item, choices: item.choices.slice(0, accom.choices) } : item);
  const list = document.getElementById("questions");
  const result = document.getElementById("result");
  const submit = document.getElementById("submit");
  const math = s => s.replace(/\[\[(.+?)\]\]/g, (_, m) =>
    `<span class="mt">${m.replace(/[A-Za-z]/g, "<i>$&</i>")}</span>`);
  // Sign-in box (first name, last initial, period, remembered on this device); a finished attempt goes to /api/scores.
  const mem = { get(k) { try { return localStorage.getItem(k) || ""; } catch { return ""; } }, set(k, v) { try { localStorage.setItem(k, v); } catch {} } };
  document.querySelector("label.name")?.remove();
  if (!practice) list.insertAdjacentHTML("beforebegin", `<div class="card who"><b>Your name and class period</b> <span class="muted">(your score goes to your teacher)</span>
    <div class="whorow"><label class="name">First name <input id="first" autocomplete="given-name" maxlength="24"></label>
    <label class="name">Last initial <input id="initial" maxlength="1"></label>
    <label class="name">Period <select id="period"><option value="">Pick</option>${[1, 2, 3, 4, 5, 6, 7, 8].map(n => `<option>${n}</option>`).join("")}</select></label></div></div>`);
  const who = practice ? [] : ["first", "initial", "period"].map(id => document.getElementById(id));
  // finished but not sent yet (name was blank)? filling in the last box sends the score by itself
  who.forEach(el => { el.value = mem.get("mc-" + el.id); el.addEventListener("change", () => { mem.set("mc-" + el.id, el.value.trim()); if (attempt && !sent) send(); }); });
  result.insertAdjacentHTML("afterend", '<p id="saved" class="card" hidden></p>');
  const saved = document.getElementById("saved");
  let attempt = null, sent = false;  // attempt = {score, total, missed} once finished; null while working
  async function send() {
    const [first, initial, period] = who.map(el => el.value.trim());
    const again = ' <button type="button" id="resend">Send score</button>';
    saved.hidden = false;
    if (!first || !initial || !period) { saved.innerHTML = "<b>Your score is not sent yet.</b> Type your first name, last initial and period at the top. It sends by itself, or press" + again; return; }
    saved.textContent = "Sending your score…";
    try {
      const r = await fetch("/api/scores", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ first, initial, period, page: location.pathname, title: document.title, ...attempt }) });
      if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error || r.status);
      sent = true;
      saved.innerHTML = `<b class="ok">✓ Score sent to your teacher</b> (${first} ${initial}., period ${period}). Want a better score? Press <b>Start over</b> and try again.`;
    } catch (e) { saved.innerHTML = `Your score did not send (${e.message}). Check your internet, then press` + again; }
  }
  saved.addEventListener("click", e => { if (e.target.id === "resend") send(); });
  function finish() {
    const fs = [...list.querySelectorAll("fieldset")];
    const missed = fs.map((f, n) => f.querySelector("input:checked[value='0']") ? 0 : n + 1).filter(Boolean);
    attempt = { score: fs.length - missed.length, total: fs.length, missed }; sent = false;
    send();
  }
  // Hint button on each bell work and homework question (none on exit tickets, quizzes, reviews): a Desmos tip picked from the question text (an item's own `hint` wins).
  const hints = /bellwork|homework/i.test(decodeURIComponent(location.pathname)) || window.MC.questions.some(q => q.hint);
  const DESMOS = '<a href="https://www.desmos.com/calculator" target="_blank" rel="noopener">Desmos</a>';
  const ONE_VAR = `“At least” or “no less than” means ≥; “at most” or “no more than” means ≤. On a number line use a closed dot for ≤ or ≥ and an open dot for &lt; or &gt;, then shade the side that works. Check by plugging in a number, or type it in ${DESMOS} to see the shaded side.`;
  const hintFor = item => { const t = (item.q + " " + item.choices.join(" ")).replace(/<[^>]*>/g, " "); return item.hint || (
    /[≤≥]|\s[<>]=?\s|&[lg]t;|at least|at most|no more than|no less than/i.test(t) && !/\by\b/.test(t) ? ONE_VAR
    : /[≤≥]|\s[<>]=?\s|&[lg]t;/.test(t)
      ? `Open ${DESMOS} and type the inequality (type <b>&lt;=</b> for ≤ and <b>&gt;=</b> for ≥). Solid line means ≤ or ≥; dashed means &lt; or &gt;. The shaded side holds the solutions. Two inequalities? The answer is where the shadings overlap. Checking a point? See if it sits in the shading.`
    : (item.q.match(/=/g) || []).length >= 2 || /system|intersect|both equations/i.test(item.q)
      ? `Open ${DESMOS} and type each equation on its own line. Click where the lines cross: that point (x, y) is the solution. Parallel lines = no solution; the same line = infinitely many. You can also plug each answer choice into both equations.`
      : `Open ${DESMOS} and type the equation to check your work, or plug each answer choice back in and see which one works.`); };
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  function render() {
    list.innerHTML = questions.map((item, n) => {
      const order = shuffle(item.choices.map((_, i) => i));
      return `<li class="card"><fieldset>
        <legend>${math(item.q)}${item.se ? ` <span class="se">(SE p. ${item.se})</span>` : ""}</legend>${item.extra || ""}
        ${order.map((c, k) => `<label class="choice" data-c="${c}"><input type="radio" name="q${n}" value="${c}">
          <span class="letter">${(item.letters || "ABCD")[k]}</span><span>${math(item.choices[c])}</span></label>`).join("")}
        <p class="why" hidden></p></fieldset>${hints ? '<button type="button" class="ghost tip">💡 Hint</button>' : ""}${accom.readAloud ? '<button type="button" class="ghost say">Read aloud</button>' : ""}${hints ? `<p class="hint" hidden>${math(hintFor(item))}</p>` : ""}</li>`;
    }).join("");
    result.hidden = true; saved.hidden = true; attempt = null;
    if (submit) submit.disabled = true;
    update();
  }

  // Marks one question: green on the right answer, red on a wrong pick, then the explanation.
  function grade(fs, n) {
    const picked = fs.querySelector("input:checked");
    const ok = picked && picked.value === "0";
    fs.querySelector('[data-c="0"]').classList.add("right");
    if (picked && !ok) picked.parentElement.classList.add("wrong");
    const why = fs.querySelector(".why");
    why.innerHTML = (ok ? '<b class="ok">Correct.</b> ' : `<b class="no">Incorrect.</b> The answer is ${math(questions[n].choices[0])}. `) + math(questions[n].why);
    why.hidden = false;
    fs.disabled = true;
    return ok;
  }

  const answered = () => list.querySelectorAll("input:checked").length;

  function update() {
    if (practice) return;
    const done = answered(), total = questions.length;
    if (mode === "homework") {
      const right = list.querySelectorAll("fieldset:disabled input:checked[value='0']").length;
      result.hidden = done === 0;
      result.innerHTML = done < total
        ? `${done} of ${total} answered · ${right} correct`
        : `Finished: <b>${right} of ${total}</b> correct (${Math.round(100 * right / total)}%).`;
      if (done === total && !attempt) finish();
    } else {
      submit.disabled = done < total;
      submit.textContent = done < total ? `Submit (${done} of ${total} answered)` : "Submit quiz";
    }
  }

  list.addEventListener("change", e => {
    if (practice) {  // wrong pick: "Incorrect", try again (answer stays hidden); right pick: "Correct" + why, question locks
      const fs = e.target.closest("fieldset"), n = +e.target.name.slice(1), why = fs.querySelector(".why");
      fs.querySelectorAll(".choice").forEach(c => c.classList.remove("wrong"));
      if (e.target.value === "0") return grade(fs, n);
      e.target.parentElement.classList.add("wrong");
      why.innerHTML = '<b class="no">Incorrect.</b> Try again.'; why.hidden = false;
      return;
    }
    if (mode === "homework") grade(e.target.closest("fieldset"), +e.target.name.slice(1));
    update();
  });

  list.addEventListener("click", e => {  // Hint toggles the tip; Read aloud reads the question and its choices in on-screen order
    if (e.target.classList.contains("tip")) { const h = e.target.closest("li").querySelector(".hint"); h.hidden = !h.hidden; return; }
    if (!e.target.classList.contains("say") || !window.speechSynthesis) return;
    const li = e.target.closest("li");
    const text = li.querySelector("legend").textContent + ". " +
      [...li.querySelectorAll(".choice")].map(c => c.textContent.trim().replace(/\s+/, ". ")).join(". ");
    speechSynthesis.cancel();
    speechSynthesis.speak(new SpeechSynthesisUtterance(text.replace(/−/g, " minus ")));
  });

  if (submit) submit.addEventListener("click", () => {
    const right = [...list.querySelectorAll("fieldset")].filter(grade).length;
    const name = who.slice(0, 2).map(el => el.value.trim()).join(" ");
    submit.disabled = true;
    result.innerHTML = `${name.trim() ? `<b>${name.replace(/[<>&]/g, "")}.</b> · ` : ""}Score: <b>${right} of ${questions.length}</b> (${Math.round(100 * right / questions.length)}%) · ${new Date().toLocaleString()}`;
    result.hidden = false;
    result.scrollIntoView({ behavior: "smooth", block: "center" });
    finish();
  });

  document.getElementById("reset").addEventListener("click", () => { attempt = null; saved.hidden = true; render(); window.scrollTo(0, 0); });
  render();
})();
