"""Fall Semester Exam review: four 27-item reviews (in class, at home, extra practice 1 and 2), 3 items for each of the 9 skills the exam tests
(A1.4.C best fit, A1.4.B correlation vs causation, A1.4.A r, A1.12.A functions, A1.3.E transformations,
A1.2.G vertical/horizontal lines, A1.2.F perpendicular, A1.2.E parallel, A1.2.D direct variation).
Skill-based with new numbers and contexts: the exam (assessment/SEMESTER EXAM) is secure and is never copied.
Online (instant feedback, general / 504 / IEP) + printed sheets, keys and steps-to-solve keys in Semester Exam Review/.
Run:  python scripts/make_semester_review.py   then lock the keys with lock_keys.py before committing."""
from fractions import Fraction as F
import make_m3t1_lessons as L
import make_m3t1_bell_1119 as B

bq = L.bq
DIR = L.ROOT / "Semester Exam Review"


def grid(xr=(-6, 6), yr=(-6, 6), lines=(), pts=(), every=2, size=220, xlab="x", ylab="y"):
    """Coordinate grid with tick numbers. lines: ("v", x) vertical, ("h", y) horizontal, or (m, b) for y = mx + b. pts: (x, y)."""
    u = size / (xr[1] - xr[0]); h = (yr[1] - yr[0]) * u
    X = lambda x: round((x - xr[0]) * u, 1); Y = lambda y: round((yr[1] - y) * u, 1)
    g = "".join(f'<line x1="{X(i)}" y1="0" x2="{X(i)}" y2="{h}"/>' for i in range(xr[0], xr[1] + 1))
    g += "".join(f'<line x1="0" y1="{Y(j)}" x2="{size}" y2="{Y(j)}"/>' for j in range(yr[0], yr[1] + 1))
    ax, ay = min(max(0, xr[0]), xr[1]), min(max(0, yr[0]), yr[1])  # axes at 0, or on the grid edge
    s = (f'<svg viewBox="-22 -16 {size + 40} {h + 38}" width="{size + 40}" role="img" aria-label="graph" '
         f'style="display:block;margin:8px 0;font:11px system-ui;color:inherit">'
         f'<g stroke="currentColor" stroke-opacity=".18">{g}</g>'
         f'<g stroke="currentColor" stroke-width="1.5"><line x1="0" y1="{Y(ay)}" x2="{size}" y2="{Y(ay)}"/>'
         f'<line x1="{X(ax)}" y1="0" x2="{X(ax)}" y2="{h}"/></g>'
         f'<text x="{size + 3}" y="{Y(ay) + 4}" fill="currentColor" font-style="italic">{xlab}</text>'
         f'<text x="{X(ax) + 4}" y="-5" fill="currentColor" font-style="italic">{ylab}</text>')
    for i in range(xr[0], xr[1] + 1):
        if i % every == 0 and i != ax:
            s += f'<text x="{X(i)}" y="{Y(ay) + 13}" fill="currentColor" text-anchor="middle">{i}</text>'
    for j in range(yr[0], yr[1] + 1):
        if j % every == 0 and j != ay:
            s += f'<text x="{X(ax) - 4}" y="{Y(j) + 4}" fill="currentColor" text-anchor="end">{j}</text>'
    line = lambda a, b, c, d: f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#2f6fdd" stroke-width="2.4"/>'
    for ln in lines:
        if ln[0] == "v": s += line(X(ln[1]), 0, X(ln[1]), h)
        elif ln[0] == "h": s += line(0, Y(ln[1]), size, Y(ln[1]))
        else:
            m, b = ln
            xs = sorted([xr[0], xr[1]] + ([(yr[0] - b) / m, (yr[1] - b) / m] if m else []))[1:3] if m else list(xr)
            s += line(X(xs[0]), Y(m * xs[0] + b), X(xs[1]), Y(m * xs[1] + b))
    for x, y in pts:
        s += f'<circle cx="{X(x)}" cy="{Y(y)}" r="3.6" fill="#2f6fdd"/>'
    return s + "</svg>"


FIT = "a line of best fit follows the trend: falling → negative slope, rising → positive slope; the y-intercept is where it starts"
CAUSE = "causation means one thing directly makes the other happen; a correlation alone does not prove it"
R = "r near 1 or −1 is strong, near 0 is weak; the sign gives the direction"
FUNC = "a function gives each input [[x]] exactly one output [[y]] (vertical line test)"
SHIFT = "[[f(x − h) + k]]: right [[h]], up [[k]]; [[(x + h)]] moves left; shifts keep the same slope"
VH = "[[x = a]] is vertical (slope undefined); [[y = b]] is horizontal (slope 0)"
PERP = "perpendicular slopes are opposite reciprocals: flip the fraction and change the sign"
PAR = "parallel lines have the same slope and different [[y]]-intercepts"
DV = "direct variation: [[y = kx]], with [[k = y ÷ x]]"

DOWN = grid((0, 10), (0, 10), pts=[(0, 9.2), (2, 7.8), (4, 7.1), (6, 5.8), (8, 5.1), (10, 3.9)])
UPTIGHT = grid((0, 10), (0, 10), pts=[(1, 1.3), (2, 2.4), (3, 2.9), (4, 4.2), (5, 5.1), (6, 5.8), (7, 7.2), (8, 7.9), (9, 9.1)])
UP = grid((0, 10), (0, 10), pts=[(1, 2.9), (2, 3.4), (3, 4.6), (4, 5.1), (6, 6.9), (7, 7.4), (9, 9.3)])
LOOSE = grid((0, 10), (0, 10), pts=[(1, 7), (2, 4), (2, 8.5), (3, 6), (4, 7.5), (5, 3.5), (6, 6), (7, 2.5), (8, 5.5), (9, 3)])

IN_CLASS = [
 # A1.4.C line of best fit
 bq("The scatter plot shows data that falls from left to right." + DOWN + "Which equation best represents the line of best fit?",
    ["[[y = −0.5x + 9]]", "[[y = 0.5x + 9]]", "[[y = −2x + 9]]", "[[y = −0.5x + 2]]"],
    "The data falls, so the slope is negative. It starts near 9 and drops about 1 for every 2 across: slope [[−0.5]]. [[−2x]] drops far too fast.", FIT,
    ["The points fall left to right: negative slope.", "Starts near [[(0, 9)]]: [[b ≈ 9]].", "Drops about 1 every 2 units: [[m ≈ −0.5]]."]),
 bq("The line of best fit [[y = −1.5x + 20]] models mistakes [[y]] after [[x]] hours of practice. Predict the mistakes after 6 hours.",
    ["[[11]]", "[[29]]", "[[20]]", "[[14]]"],
    "Substitute [[x = 6]]: [[−1.5(6) + 20 = −9 + 20 = 11]]. 29 adds the 9 instead of subtracting.", "substitute [[x]] into the equation",
    ["Substitute: [[y = −1.5(6) + 20]].", "[[−9 + 20 = 11]]."]),
 bq("A tree's height (feet) is modeled by [[y = 2.4x + 15]], where [[x]] is its age in years. What does 2.4 mean?",
    ["The tree grows about 2.4 feet each year.", "The tree was 2.4 feet tall when planted.", "The tree will be 2.4 years old.", "The tree grows 15 feet each year."],
    "2.4 is the slope, the rate of change: feet per year. 15 is the starting height.", "slope = rate of change; [[y]]-intercept = starting value",
    ["2.4 multiplies [[x]] (years): it is the slope.", "Slope = feet per year."]),
 # A1.4.B correlation vs causation
 bq("Which situation shows causation?",
    ["Hours a space heater runs and the electric bill", "Sales of ice skates and sales of soup", "Shoe size and reading level of children", "Umbrella sales and car accidents"],
    "Running the heater uses electricity, which directly raises the bill. The others rise together because of a third factor (cold, age, rain).", CAUSE,
    ["Ask: does one directly make the other happen?", "Heater running → uses electricity → higher bill."]),
 bq("The number of firefighters at a fire and the damage done have [[r = 0.91]]. Which conclusion is best?",
    ["There is a strong positive association, but firefighters do not cause the damage.", "More firefighters cause more damage.",
     "There is a weak positive association.", "There is a strong negative association."],
    "0.91 is strong and positive. Bigger fires bring more firefighters AND more damage, so it is not causation.", CAUSE,
    ["0.91 is close to 1: strong positive.", "A third factor (fire size) explains both: not causation."]),
 bq("Hours of TV watched and minutes of exercise have [[r = −0.88]]. Which statement is true?",
    ["There is a strong negative association.", "Watching TV causes people to exercise less.", "There is a weak negative association.", "There is a strong positive association."],
    "−0.88 is close to −1: strong and negative. A correlation alone does not prove causation.", R,
    ["Sign negative: as one goes up, the other goes down.", "0.88 is close to 1: strong."]),
 # A1.4.A correlation coefficient
 bq("Which correlation coefficient shows the STRONGEST linear association?", ["[[r = −0.94]]", "[[r = 0.81]]", "[[r = 0.35]]", "[[r = −0.12]]"],
    "Strength is how close [[r]] is to 1 or −1, ignoring the sign. [[|−0.94| = 0.94]] is the largest.", R,
    ["Ignore the signs: 0.94, 0.81, 0.35, 0.12.", "The largest, 0.94, is strongest."]),
 bq("A data set has [[r = 0.27]]. How is the association described?", ["weak positive", "strong positive", "weak negative", "strong negative"],
    "0.27 is positive and close to 0, so it is weak positive.", R, ["Positive sign: positive.", "0.27 is near 0: weak."]),
 bq("Which value of [[r]] best fits this scatter plot?" + UPTIGHT, ["[[r = 0.97]]", "[[r = −0.97]]", "[[r = 0.15]]", "[[r = −0.2]]"],
    "The points rise and sit very close to a line: strong positive, close to 1.", R,
    ["The points rise: positive.", "They hug a line: strong, close to 1."]),
 # A1.12.A functions
 bq("Which equation does NOT represent [[y]] as a function of [[x]]?", ["[[x = 4]]", "[[y = 4]]", "[[y = 4x]]", "[[y = x + 4]]"],
    "[[x = 4]] is a vertical line: the input 4 has infinitely many outputs. [[y = 4]] is a function (every input gives 4).", FUNC,
    ["Picture each graph.", "[[x = 4]] is vertical: it fails the vertical line test."]),
 bq("Which set of ordered pairs is NOT a function?",
    ["[[{(2, 5), (3, 7), (2, −1), (4, 0)}]]", "[[{(1, 3), (2, 3), (3, 3), (4, 3)}]]", "[[{(−1, 0), (0, 1), (1, 2), (2, 3)}]]", "[[{(5, −2), (6, −2), (7, 4), (8, 9)}]]"],
    "The input 2 goes to both 5 and −1. Repeated OUTPUTS (like all the 3s) are fine.", FUNC,
    ["Look for an [[x]]-value that repeats.", "2 repeats with different [[y]]-values: not a function."]),
 bq("Why is [[{(1, 3), (1, 6), (2, 8)}]] NOT a function?",
    ["The input 1 has two different outputs.", "The outputs are all different.", "There are only three points.", "The input 2 has no output."],
    "A function gives each input exactly one output; 1 → 3 and 1 → 6 breaks that.", FUNC,
    ["Check each input.", "1 appears twice with different outputs."]),
 # A1.3.E transformations
 bq("Which equation shifts [[f(x) = 3x]] up 2 units and left 4 units?", ["[[y = 3(x + 4) + 2]]", "[[y = 3(x − 4) + 2]]", "[[y = 3(x + 4) − 2]]", "[[y = 3(x − 4) − 2]]"],
    "Left 4 is inside: [[(x + 4)]]. Up 2 is outside: [[+ 2]]. [[(x − 4)]] would move right.", SHIFT,
    ["Left 4 → replace [[x]] with [[(x + 4)]].", "Up 2 → add 2 outside: [[3(x + 4) + 2]]."]),
 bq("[[f(x) = −x]] and [[g(x) = f(x) + 5]]. Which statement is true?",
    ["[[g]] is [[f]] translated up 5, and the lines are parallel.", "[[g]] is steeper than [[f]].", "The lines are not parallel.", "[[g]] is [[f]] translated right 5."],
    "Adding 5 outside moves the graph up 5. The slope stays [[−1]], so the lines are parallel.", SHIFT,
    ["[[+ 5]] outside: up 5.", "Same slope [[−1]]: parallel, not steeper."]),
 bq("[[f(x) = x]] and [[g(x) = f(x − 2)]]. How does the graph of [[f]] move to make [[g]]?",
    ["2 units right", "2 units left", "2 units up", "2 units down"],
    "[[x − 2]] inside moves the graph right 2 (the opposite of the sign).", SHIFT,
    ["The change is inside the parentheses: left/right.", "[[x − 2]] → right 2."]),
 # A1.2.G vertical / horizontal lines
 bq("What are the equation and slope of the line on the grid?" + grid(lines=[("v", -2)]),
    ["[[x = −2]]; slope undefined", "[[y = −2]]; slope 0", "[[x = −2]]; slope 0", "[[y = −2]]; slope undefined"],
    "The line is vertical and crosses the [[x]]-axis at −2, so [[x = −2]]. Vertical lines have an undefined slope.", VH,
    ["Vertical line: equation [[x = ]] the number it crosses.", "Vertical: run is 0, slope undefined."]),
 bq("What is the equation of the line through [[(5, 1)]] and [[(−3, 1)]]?", ["[[y = 1]]; slope 0", "[[x = 1]]; slope undefined", "[[y = x + 1]]; slope 1", "[[x = 5]]; slope 0"],
    "Both [[y]]-values are 1, so the line is horizontal: [[y = 1]], slope [[(1 − 1) ÷ (−3 − 5) = 0]].", VH,
    ["The [[y]]-values match: horizontal.", "[[y = 1]], slope 0."]),
 bq("The line [[y = 6]] is ______ to the [[y]]-axis.", ["perpendicular", "parallel", "the same line as", "neither parallel nor perpendicular"],
    "[[y = 6]] is horizontal; the [[y]]-axis is vertical. Horizontal and vertical lines are perpendicular.", VH,
    ["[[y = 6]] is horizontal.", "Horizontal ⟂ vertical."]),
 # A1.2.F perpendicular lines
 bq("Which line passes through [[(4, 1)]] and is perpendicular to the line on the grid?" + grid(lines=[(2, -1)]),
    ["[[y = −(1/2)x + 3]]", "[[y = 2x − 7]]", "[[y = (1/2)x − 1]]", "[[y = −(1/2)x − 1]]"],
    "The line has slope 2, so the perpendicular slope is [[−1/2]]. [[1 = −(1/2)(4) + b]] gives [[b = 3]].", PERP,
    ["Read the slope: up 2, over 1 → [[m = 2]].", "Perpendicular slope: [[−1/2]].", "Use [[(4, 1)]]: [[1 = −2 + b]], [[b = 3]]."]),
 bq("A line passes through [[(−1, 2)]] and [[(3, 8)]]. Which equation is perpendicular to it?",
    ["[[y = −(2/3)x + 1]]", "[[y = (3/2)x + 1]]", "[[y = −(3/2)x + 1]]", "[[y = (2/3)x + 1]]"],
    "Slope [[= (8 − 2) ÷ (3 − (−1)) = 6/4 = 3/2]]. The opposite reciprocal is [[−2/3]].", PERP,
    ["Slope: [[6 ÷ 4 = 3/2]].", "Flip and change the sign: [[−2/3]]."]),
 bq("What is the slope of a line perpendicular to [[2x + 5y = 10]]?", ["[[5/2]]", "[[−2/5]]", "[[−5/2]]", "[[2/5]]"],
    "Solve for [[y]]: [[y = −(2/5)x + 2]], slope [[−2/5]]. The opposite reciprocal is [[5/2]].", PERP,
    ["[[5y = −2x + 10]] → [[y = −(2/5)x + 2]].", "Flip and change the sign: [[5/2]]."]),
 # A1.2.E parallel lines
 bq("Which line passes through [[(2, −1)]] and is parallel to [[6x + 3y = 9]]?", ["[[y = −2x + 3]]", "[[y = 2x − 5]]", "[[y = −2x + 9]]", "[[y = −(1/2)x]]"],
    "[[3y = −6x + 9]] → slope [[−2]]. [[−1 = −2(2) + b]] gives [[b = 3]].", PAR,
    ["Slope of [[6x + 3y = 9]]: [[−6 ÷ 3 = −2]].", "Use [[(2, −1)]]: [[−1 = −4 + b]], [[b = 3]]."]),
 bq("Which pair of points makes a line parallel to [[y = (2/3)x − 1]]?", ["[[(0, 1), (3, 3)]]", "[[(1, 2), (3, 5)]]", "[[(0, 0), (2, −3)]]", "[[(−3, 1), (0, −1)]]"],
    "Slope [[(3 − 1) ÷ (3 − 0) = 2/3]], the same slope.", PAR,
    ["Find each slope: rise ÷ run.", "Only [[(0, 1), (3, 3)]] gives [[2/3]]."]),
 bq("Are [[y = 4x + 1]] and [[8x − 2y = 6]] parallel?", ["Yes; both slopes are 4.", "No; the slopes are 4 and 8.", "No; they are perpendicular.", "Yes; they have the same [[y]]-intercept."],
    "[[−2y = −8x + 6]] → [[y = 4x − 3]]. Same slope 4, different intercepts: parallel.", PAR,
    ["Rewrite: [[y = 4x − 3]].", "Slopes 4 and 4: parallel."]),
 # A1.2.D direct variation
 bq("[[y]] varies directly with [[x]], and [[y = 18]] when [[x = 3]]. Find [[y]] when [[x = 10]].", ["[[60]]", "[[25]]", "[[54]]", "[[30]]"],
    "[[k = 18 ÷ 3 = 6]], so [[y = 6x = 6(10) = 60]].", DV, ["[[k = 18 ÷ 3 = 6]].", "[[y = 6(10) = 60]]."]),
 bq("Maria's pay: 3 h → $36, 5 h → $60, 8 h → $96. Jada's pay is [[y = 13.5x]]. Who earns more per hour?",
    ["Jada: $13.50 per hour vs. Maria's $12", "Maria: $12 per hour vs. Jada's $13.50", "Maria: $36 per hour", "They earn the same"],
    "Maria: [[36 ÷ 3 = 12]] per hour. Jada: [[13.5]]. [[13.5 > 12]].", DV, ["Maria: [[k = 36 ÷ 3 = 12]].", "Jada: [[k = 13.5]], which is more."]),
 bq("Pay varies directly with hours worked. Leo earned $72 for 6 hours. Which equation models his pay [[y]] for [[x]] hours?",
    ["[[y = 12x]]", "[[y = 6x]]", "[[y = 72x]]", "[[y = (1/12)x]]"], "[[k = 72 ÷ 6 = 12]], so [[y = 12x]].", DV,
    ["[[k = y ÷ x = 72 ÷ 6]].", "[[k = 12]]: [[y = 12x]]."]),
]

AT_HOME = [
 # A1.4.C
 bq("Which equation best represents the line of best fit for this scatter plot?" + UP,
    ["[[y = 0.8x + 2]]", "[[y = −0.8x + 2]]", "[[y = 8x + 2]]", "[[y = 0.8x + 8]]"],
    "The data rises, starts near 2, and goes up about 4 for every 5 across: slope [[0.8]]. [[8x]] rises far too fast.", FIT,
    ["The points rise: positive slope.", "Starts near [[(0, 2)]]: [[b ≈ 2]].", "Up about 4 every 5: [[m ≈ 0.8]]."]),
 bq("A line of best fit [[y = 3.5x + 40]] models test score [[y]] after [[x]] hours of studying. Predict the score for 8 hours.",
    ["[[68]]", "[[28]]", "[[43.5]]", "[[320]]"], "[[3.5(8) + 40 = 28 + 40 = 68]]. 28 forgets to add the 40.", "substitute [[x]] into the equation",
    ["Substitute: [[y = 3.5(8) + 40]].", "[[28 + 40 = 68]]."]),
 bq("The temperature of coffee (°F) is modeled by [[y = −1.2x + 180]], [[x]] in minutes. What does 180 mean?",
    ["The coffee starts at about 180°F.", "The coffee cools 180° each minute.", "The coffee cools 1.2° each minute.", "After 180 minutes the coffee is 0°F."],
    "180 is the [[y]]-intercept: the temperature when [[x = 0]], at the start. 1.2 is the cooling rate.", "slope = rate of change; [[y]]-intercept = starting value",
    ["180 is the constant term: the [[y]]-intercept.", "It is the value at [[x = 0]], the start."]),
 # A1.4.B
 bq("Which situation shows causation?",
    ["Minutes a faucet runs and gallons of water used", "Number of pools open and number of sunburns", "Sales of gloves and sales of scarves", "Ice cream sales and shark sightings"],
    "Running the faucet directly uses water. The others rise together because of the weather.", CAUSE,
    ["Ask: does one directly make the other happen?", "Faucet running → water used."]),
 bq("Hours of phone use at night and hours of sleep have [[r = −0.92]]. It is logical to expect that:",
    ["There is a strong negative association between the variables.", "The student will sleep 0 hours.", "There is a weak association.", "More phone use will increase sleep."],
    "−0.92 is close to −1: strong and negative. As phone use goes up, sleep tends to go down.", R,
    ["Negative sign: one up, the other down.", "0.92 is close to 1: strong."]),
 bq("Ice cream sales and swimming pool visits have [[r = 0.85]]. Why is this NOT causation?",
    ["A third factor, hot weather, likely increases both.", "Because [[r]] is less than 1.", "Because the correlation is negative.", "Because the association is weak."],
    "Hot weather drives both. A strong correlation still does not prove one causes the other.", CAUSE,
    ["Ask: does eating ice cream make people swim?", "No: hot weather causes both."]),
 # A1.4.A
 bq("Which correlation coefficient shows a weak negative correlation?", ["[[r = −0.21]]", "[[r = −0.89]]", "[[r = 0.21]]", "[[r = 0.93]]"],
    "Negative sign and close to 0: [[−0.21]]. [[−0.89]] is strong negative.", R, ["Negative: −0.21 or −0.89.", "Close to 0 is weak: [[−0.21]]."]),
 bq("A data set has [[r = −0.97]]. How is the association described?", ["strong negative", "weak negative", "strong positive", "no association"],
    "−0.97 is very close to −1: strong negative.", R, ["Negative sign: negative.", "0.97 is close to 1: strong."]),
 bq("Which value of [[r]] best fits this scatter plot?" + LOOSE, ["[[r = −0.4]]", "[[r = 0.4]]", "[[r = −0.98]]", "[[r = 0.98]]"],
    "The points fall overall but are spread out: weak negative.", R, ["The trend falls: negative.", "The points are spread out: weak, near 0."]),
 # A1.12.A
 bq("Which set of ordered pairs represents a function?",
    ["[[{(−2, 3), (0, 3), (2, 3)}]]", "[[{(1, 2), (1, −2), (4, 4)}]]", "[[{(0, 1), (3, 5), (0, 7)}]]", "[[{(5, 5), (5, 6), (6, 6)}]]"],
    "Each input −2, 0, 2 appears once. Repeated outputs are fine. The others repeat an input.", FUNC,
    ["Look for an [[x]] that repeats with different [[y]]-values.", "Only the first set has no repeated [[x]]."]),
 bq("Which equation represents [[y]] as a function of [[x]]?", ["[[y = −5x + 2]]", "[[x = 7]]", "[[x = y² + 2]]", "[[x = −1]]"],
    "[[y = −5x + 2]] gives one [[y]] for each [[x]]. [[x = 7]] is vertical; in [[x = y² + 2]], [[x = 3]] gives [[y = 1]] and [[y = −1]].", FUNC,
    ["Vertical lines are not functions.", "[[x = y² + 2]]: one [[x]], two [[y]]-values."]),
 bq("Does the graph show [[y]] as a function of [[x]]?" + grid(lines=[("v", 3)]),
    ["No, because the input [[x = 3]] has many outputs.", "Yes, because it is a straight line.", "Yes, because each [[y]] has one [[x]].", "No, because the slope is 0."],
    "The vertical line [[x = 3]] fails the vertical line test: one input, infinitely many outputs.", FUNC,
    ["Draw a vertical line through the graph.", "It touches the graph at more than one point: not a function."]),
 # A1.3.E
 bq("Which equation shifts [[f(x) = −2x]] right 3 units and up 1 unit?", ["[[y = −2(x − 3) + 1]]", "[[y = −2(x + 3) + 1]]", "[[y = −2(x − 3) − 1]]", "[[y = −2(x + 3) − 1]]"],
    "Right 3 is inside: [[(x − 3)]]. Up 1 is outside: [[+ 1]].", SHIFT, ["Right 3 → [[(x − 3)]].", "Up 1 → [[+ 1]]: [[−2(x − 3) + 1]]."]),
 bq("[[f(x) = (1/2)x]] and [[g(x) = f(x) − 6]]. Which statement is true?",
    ["[[g]] is 6 units below [[f]], and the lines are parallel.", "[[g]] is 6 units right of [[f]].", "[[g]] is steeper than [[f]].", "The lines intersect at the origin."],
    "Subtracting 6 outside moves the graph down 6. The slope stays [[1/2]]: parallel.", SHIFT, ["[[− 6]] outside: down 6.", "Same slope: parallel."]),
 bq("Which transformation maps [[f(x) = x]] onto [[g(x) = x + 4]]?", ["a translation 4 units up", "a translation 4 units down", "a translation 4 units right", "making the line 4 times steeper"],
    "[[+ 4]] outside the function moves every point up 4. The slope stays 1.", SHIFT, ["[[g(x) = f(x) + 4]].", "[[+ 4]] outside: up 4."]),
 # A1.2.G
 bq("What are the equation and slope of the line on the grid?" + grid(lines=[("h", 3)]),
    ["[[y = 3]]; slope 0", "[[x = 3]]; slope undefined", "[[y = 3]]; slope undefined", "[[x = 3]]; slope 0"],
    "The line is horizontal and crosses the [[y]]-axis at 3: [[y = 3]], slope 0.", VH, ["Horizontal line: [[y = ]] the number it crosses.", "Horizontal: rise is 0, slope 0."]),
 bq("What is the equation of the line through [[(−4, 2)]] and [[(−4, −5)]]?", ["[[x = −4]]; slope undefined", "[[y = −4]]; slope 0", "[[x = −4]]; slope 0", "[[y = 2]]; slope 0"],
    "Both [[x]]-values are −4: a vertical line, [[x = −4]]. Run [[= 0]], so the slope is undefined.", VH, ["The [[x]]-values match: vertical.", "[[x = −4]], slope undefined."]),
 bq("Which line is parallel to the [[x]]-axis?", ["[[y = −1]]", "[[x = −1]]", "[[y = −x]]", "[[x = 0]]"],
    "The [[x]]-axis is horizontal, and [[y = −1]] is horizontal. [[x = 0]] is the [[y]]-axis itself.", VH, ["The [[x]]-axis is horizontal.", "Horizontal lines are [[y = b]]: [[y = −1]]."]),
 # A1.2.F
 bq("Which line passes through [[(2, 5)]] and is perpendicular to the line on the grid?" + grid(lines=[(-1, 2)]),
    ["[[y = x + 3]]", "[[y = −x + 7]]", "[[y = x − 3]]", "[[y = −x + 3]]"],
    "The line falls 1 for every 1 across: slope [[−1]]. Perpendicular slope 1. [[5 = 2 + b]] gives [[b = 3]].", PERP,
    ["Read the slope: [[m = −1]].", "Perpendicular slope: 1.", "Use [[(2, 5)]]: [[b = 3]]."]),
 bq("A line passes through [[(−2, 1)]] and [[(4, 5)]]. Which equation is perpendicular to it?",
    ["[[y = −(3/2)x + 2]]", "[[y = (2/3)x + 2]]", "[[y = −(2/3)x + 2]]", "[[y = (3/2)x + 2]]"],
    "Slope [[= (5 − 1) ÷ (4 − (−2)) = 4/6 = 2/3]]. The opposite reciprocal is [[−3/2]].", PERP, ["Slope: [[4 ÷ 6 = 2/3]].", "Flip and change the sign: [[−3/2]]."]),
 bq("What is the slope of a line perpendicular to [[3x − 4y = 8]]?", ["[[−4/3]]", "[[3/4]]", "[[4/3]]", "[[−3/4]]"],
    "[[−4y = −3x + 8]] → [[y = (3/4)x − 2]], slope [[3/4]]. The opposite reciprocal is [[−4/3]].", PERP,
    ["[[y = (3/4)x − 2]].", "Flip and change the sign: [[−4/3]]."]),
 # A1.2.E
 bq("Which line passes through [[(−3, 4)]] and is parallel to [[10x + 5y = 4]]?", ["[[y = −2x − 2]]", "[[y = −2x + 4]]", "[[y = 2x + 10]]", "[[y = (1/2)x]]"],
    "[[5y = −10x + 4]] → slope [[−2]]. [[4 = −2(−3) + b = 6 + b]] gives [[b = −2]].", PAR,
    ["Slope: [[−10 ÷ 5 = −2]].", "Use [[(−3, 4)]]: [[4 = 6 + b]], [[b = −2]]."]),
 bq("Which pair of points makes a line parallel to [[y = −3x + 2]]?", ["[[(0, 4), (1, 1)]]", "[[(0, 4), (3, 5)]]", "[[(1, 1), (2, 4)]]", "[[(0, 0), (3, −1)]]"],
    "Slope [[(1 − 4) ÷ (1 − 0) = −3]], the same slope.", PAR, ["Find each slope.", "Only [[(0, 4), (1, 1)]] gives [[−3]]."]),
 bq("A line passes through [[(0, −2)]] and is parallel to the line through [[(1, 1)]] and [[(3, 9)]]. What is its equation?",
    ["[[y = 4x − 2]]", "[[y = (1/4)x − 2]]", "[[y = −4x − 2]]", "[[y = 4x + 5]]"],
    "Slope [[(9 − 1) ÷ (3 − 1) = 4]]. It passes through [[(0, −2)]], so [[b = −2]].", PAR, ["Slope: [[8 ÷ 2 = 4]].", "[[(0, −2)]] is the [[y]]-intercept: [[y = 4x − 2]]."]),
 # A1.2.D
 bq("Gallons in a pool vary directly with minutes of filling. After 4 minutes there are 10 gallons. How many minutes until 35 gallons?",
    ["[[14]]", "[[87.5]]", "[[41]]", "[[8.75]]"], "[[k = 10 ÷ 4 = 2.5]] gallons per minute. [[35 = 2.5x]] → [[x = 14]].", DV,
    ["[[k = 10 ÷ 4 = 2.5]].", "[[35 ÷ 2.5 = 14]] minutes."]),
 bq("Leo reads: 2 days → 30 pages, 5 days → 75 pages, 9 days → 135 pages. Ana reads [[y = 16x]] pages in [[x]] days. Who reads more pages per day?",
    ["Ana: 16 pages per day vs. Leo's 15", "Leo: 15 pages per day vs. Ana's 16", "Leo: 30 pages per day", "They read the same"],
    "Leo: [[30 ÷ 2 = 15]] per day. Ana: 16. [[16 > 15]].", DV, ["Leo: [[k = 30 ÷ 2 = 15]].", "Ana: [[k = 16]], which is more."]),
 bq("[[y]] varies directly with [[x]], and [[y = −12]] when [[x = 4]]. Which equation shows this?", ["[[y = −3x]]", "[[y = 3x]]", "[[y = −(1/3)x]]", "[[y = −48x]]"],
    "[[k = −12 ÷ 4 = −3]], so [[y = −3x]].", DV, ["[[k = y ÷ x = −12 ÷ 4]].", "[[k = −3]]: [[y = −3x]]."]),
]

RISE = grid((0, 10), (0, 10), pts=[(0, 1.2), (1, 2.4), (2, 4.3), (3, 5.4), (4, 7.1), (5, 8.4), (6, 9.8)])
TIGHTDOWN = grid((0, 10), (0, 10), pts=[(1, 8.8), (2, 8.1), (3, 7.0), (4, 6.2), (5, 4.9), (6, 4.1), (7, 3.0), (8, 2.2), (9, 1.1)])
FALL = grid((0, 10), (0, 10), pts=[(0, 8.1), (1, 7.2), (2, 6.9), (3, 6.1), (5, 5.0), (6, 4.2), (8, 3.1), (9, 2.4)])
SPREAD = grid((0, 10), (0, 10), pts=[(1, 2), (2, 5), (3, 2.5), (4, 6), (5, 4), (6, 7.5), (7, 4.5), (8, 8), (9, 6)])

EXTRA_1 = [
 # A1.4.C
 bq("Which equation best represents the line of best fit for this scatter plot?" + RISE,
    ["[[y = 1.5x + 1]]", "[[y = −1.5x + 1]]", "[[y = 1.5x + 8]]", "[[y = 0.15x + 1]]"],
    "The data rises, starts near 1, and goes up about 3 for every 2 across: slope [[1.5]]. [[0.15x]] is far too flat.", FIT,
    ["The points rise: positive slope.", "Starts near [[(0, 1)]]: [[b ≈ 1]].", "Up about 3 every 2: [[m ≈ 1.5]]."]),
 bq("The line of best fit [[y = −0.75x + 12]] models liters of water left in a cooler after [[x]] hours. Predict the water left after 8 hours.",
    ["[[6]]", "[[18]]", "[[11.25]]", "[[2]]"],
    "Substitute [[x = 8]]: [[−0.75(8) + 12 = −6 + 12 = 6]]. 18 adds the 6 instead of subtracting.", "substitute [[x]] into the equation",
    ["Substitute: [[y = −0.75(8) + 12]].", "[[−6 + 12 = 6]]."]),
 bq("A taxi ride costs [[y = 2.25x + 3.50]] dollars for [[x]] miles. What does 3.50 mean?",
    ["The ride costs $3.50 before any miles are driven.", "Each mile costs $3.50.", "The ride is 3.5 miles long.", "Each mile costs $2.25 and the whole ride costs $3.50."],
    "3.50 is the [[y]]-intercept: the cost when [[x = 0]] miles. 2.25 is the cost per mile (the slope).", "slope = rate of change; [[y]]-intercept = starting value",
    ["3.50 is the constant term: the [[y]]-intercept.", "It is the cost at [[x = 0]], before driving."]),
 # A1.4.B
 bq("Which situation shows causation?",
    ["Miles a car is driven and gallons of gas used", "Sunscreen sales and lemonade sales", "Number of libraries in a city and number of crimes", "Hot chocolate sales and number of snow days"],
    "Driving the car directly burns gas. The others rise together because of a third factor (hot weather, city size, cold weather).", CAUSE,
    ["Ask: does one directly make the other happen?", "Driving → burns gas."]),
 bq("Cities with more coffee shops have more car accidents, with [[r = 0.83]]. Which conclusion is best?",
    ["There is a strong positive association, but a third factor (city size) likely explains both.", "Coffee shops cause car accidents.",
     "There is a weak positive association.", "There is a strong negative association."],
    "0.83 is strong and positive. Bigger cities have more coffee shops AND more cars, so it is not causation.", CAUSE,
    ["0.83 is close to 1: strong positive.", "A third factor (city size) explains both: not causation."]),
 bq("Hours of video games per week and GPA have [[r = −0.86]]. Which statement is true?",
    ["There is a strong negative association.", "Video games are proven to cause lower grades.", "There is a weak positive association.", "There is a strong positive association."],
    "−0.86 is close to −1: strong and negative. A correlation alone does not prove causation.", R,
    ["Negative sign: one up, the other down.", "0.86 is close to 1: strong."]),
 # A1.4.A
 bq("Which correlation coefficient shows the WEAKEST linear association?", ["[[r = 0.08]]", "[[r = −0.65]]", "[[r = 0.72]]", "[[r = −0.99]]"],
    "Weakest is closest to 0, ignoring the sign: [[0.08]].", R, ["Ignore the signs: 0.08, 0.65, 0.72, 0.99.", "The smallest, 0.08, is weakest."]),
 bq("A data set has [[r = 0.92]]. How is the association described?", ["strong positive", "weak positive", "strong negative", "no association"],
    "0.92 is positive and close to 1: strong positive.", R, ["Positive sign: positive.", "0.92 is close to 1: strong."]),
 bq("Which value of [[r]] best fits this scatter plot?" + TIGHTDOWN, ["[[r = −0.96]]", "[[r = 0.96]]", "[[r = −0.3]]", "[[r = 0.1]]"],
    "The points fall and sit very close to a line: strong negative, close to −1.", R, ["The points fall: negative.", "They hug a line: strong, close to −1."]),
 # A1.12.A
 bq("Which set of ordered pairs represents a function?",
    ["[[{(3, −1), (4, −1), (5, 2), (6, 8)}]]", "[[{(0, 2), (1, 4), (0, −2)}]]", "[[{(7, 1), (8, 2), (7, 3)}]]", "[[{(−1, 5), (−1, 6), (2, 0)}]]"],
    "Each input 3, 4, 5, 6 appears once. The repeated output −1 is fine. The others repeat an input.", FUNC,
    ["Look for an [[x]] that repeats with different [[y]]-values.", "Only the first set has no repeated [[x]]."]),
 bq("Which line does NOT represent [[y]] as a function of [[x]]?",
    ["a vertical line through [[(5, 0)]]", "a horizontal line through [[(0, 5)]]", "a line with slope 3", "a line through the origin with slope [[−1]]"],
    "A vertical line gives the input 5 infinitely many outputs: it fails the vertical line test. Horizontal lines are functions.", FUNC,
    ["Picture each line.", "Only the vertical line fails the vertical line test."]),
 bq("Is the relation [[{(1, 4), (2, 5), (3, 6), (1, 7)}]] a function?",
    ["No; the input 1 has two outputs, 4 and 7.", "Yes; every output is different.", "Yes; there are four points.", "No; the output 7 has no input."],
    "A function gives each input exactly one output; 1 → 4 and 1 → 7 breaks that.", FUNC, ["Check each input.", "1 appears twice with different outputs."]),
 # A1.3.E
 bq("Which equation shifts [[f(x) = 4x]] down 3 units and right 1 unit?", ["[[y = 4(x − 1) − 3]]", "[[y = 4(x + 1) − 3]]", "[[y = 4(x − 1) + 3]]", "[[y = 4(x + 1) + 3]]"],
    "Right 1 is inside: [[(x − 1)]]. Down 3 is outside: [[− 3]].", SHIFT, ["Right 1 → [[(x − 1)]].", "Down 3 → [[− 3]]: [[4(x − 1) − 3]]."]),
 bq("[[f(x) = 2x]] and [[g(x) = f(x + 5)]]. How does the graph of [[f]] move to make [[g]]?", ["5 units left", "5 units right", "5 units up", "5 units down"],
    "[[x + 5]] inside moves the graph left 5 (the opposite of the sign).", SHIFT, ["The change is inside the parentheses: left/right.", "[[x + 5]] → left 5."]),
 bq("[[f(x) = −3x + 1]] and [[g(x) = f(x) − 4]]. Which statement is true?",
    ["[[g(x) = −3x − 3]], and the lines are parallel.", "[[g(x) = −3x + 5]]", "[[g(x) = −7x + 1]]", "[[g]] is steeper than [[f]]."],
    "[[−3x + 1 − 4 = −3x − 3]]: down 4. The slope stays [[−3]], so the lines are parallel.", SHIFT, ["[[− 4]] outside: down 4.", "[[1 − 4 = −3]]; same slope: parallel."]),
 # A1.2.G
 bq("What are the equation and slope of the line on the grid?" + grid(lines=[("v", 4)]),
    ["[[x = 4]]; slope undefined", "[[y = 4]]; slope 0", "[[x = 4]]; slope 0", "[[y = 4]]; slope undefined"],
    "The line is vertical and crosses the [[x]]-axis at 4: [[x = 4]], slope undefined.", VH, ["Vertical line: [[x = ]] the number it crosses.", "Vertical: run is 0, slope undefined."]),
 bq("What is the equation of the line through [[(−2, −6)]] and [[(7, −6)]]?", ["[[y = −6]]; slope 0", "[[x = −6]]; slope undefined", "[[y = −6]]; slope undefined", "[[x = 7]]; slope 0"],
    "Both [[y]]-values are −6: a horizontal line, [[y = −6]], slope 0.", VH, ["The [[y]]-values match: horizontal.", "[[y = −6]], slope 0."]),
 bq("Which line is perpendicular to [[x = 3]]?", ["[[y = −2]]", "[[x = −2]]", "[[y = 3x]]", "[[x = 0]]"],
    "[[x = 3]] is vertical. Horizontal lines ([[y = b]]) are perpendicular to it: [[y = −2]].", VH, ["[[x = 3]] is vertical.", "Vertical ⟂ horizontal: [[y = −2]]."]),
 # A1.2.F
 bq("Which line passes through [[(−3, 2)]] and is perpendicular to [[y = 3x − 4]]?", ["[[y = −(1/3)x + 1]]", "[[y = 3x + 11]]", "[[y = (1/3)x + 3]]", "[[y = −(1/3)x + 3]]"],
    "Perpendicular slope: [[−1/3]]. [[2 = −(1/3)(−3) + b = 1 + b]], so [[b = 1]].", PERP,
    ["Slope is 3: perpendicular slope [[−1/3]].", "Use [[(−3, 2)]]: [[2 = 1 + b]], [[b = 1]]."]),
 bq("A line passes through [[(2, −1)]] and [[(6, 7)]]. What is the slope of a line perpendicular to it?", ["[[−1/2]]", "[[2]]", "[[1/2]]", "[[−2]]"],
    "Slope [[= (7 − (−1)) ÷ (6 − 2) = 8/4 = 2]]. The opposite reciprocal is [[−1/2]].", PERP, ["Slope: [[8 ÷ 4 = 2]].", "Flip and change the sign: [[−1/2]]."]),
 bq("Which equation is perpendicular to [[4x + 3y = 12]]?", ["[[y = (3/4)x − 5]]", "[[y = −(4/3)x − 5]]", "[[y = −(3/4)x − 5]]", "[[y = (4/3)x − 5]]"],
    "[[3y = −4x + 12]] → slope [[−4/3]]. The opposite reciprocal is [[3/4]].", PERP, ["[[y = −(4/3)x + 4]].", "Flip and change the sign: [[3/4]]."]),
 # A1.2.E
 bq("Which line passes through [[(4, 3)]] and is parallel to [[2x − 4y = 8]]?", ["[[y = (1/2)x + 1]]", "[[y = −2x + 11]]", "[[y = (1/2)x − 2]]", "[[y = 2x − 5]]"],
    "[[−4y = −2x + 8]] → [[y = (1/2)x − 2]], slope [[1/2]]. [[3 = 2 + b]] gives [[b = 1]].", PAR,
    ["Slope: [[y = (1/2)x − 2]] → [[1/2]].", "Use [[(4, 3)]]: [[3 = 2 + b]], [[b = 1]]."]),
 bq("Which pair of points makes a line parallel to [[y = (3/4)x + 5]]?", ["[[(0, 0), (4, 3)]]", "[[(0, 0), (3, 4)]]", "[[(1, 2), (5, −1)]]", "[[(0, 5), (4, 5)]]"],
    "Slope [[(3 − 0) ÷ (4 − 0) = 3/4]], the same slope.", PAR, ["Find each slope: rise ÷ run.", "Only [[(0, 0), (4, 3)]] gives [[3/4]]."]),
 bq("Are [[y = −2x + 7]] and [[6x + 3y = 3]] parallel?", ["Yes; both slopes are −2.", "No; the slopes are −2 and 6.", "No; they are perpendicular.", "Yes; they have the same [[y]]-intercept."],
    "[[3y = −6x + 3]] → [[y = −2x + 1]]. Same slope −2, different intercepts: parallel.", PAR, ["Rewrite: [[y = −2x + 1]].", "Slopes −2 and −2: parallel."]),
 # A1.2.D
 bq("[[y]] varies directly with [[x]], and [[y = 28]] when [[x = 4]]. Find [[y]] when [[x = 9]].", ["[[63]]", "[[33]]", "[[112]]", "[[36]]"],
    "[[k = 28 ÷ 4 = 7]], so [[y = 7(9) = 63]].", DV, ["[[k = 28 ÷ 4 = 7]].", "[[y = 7(9) = 63]]."]),
 bq("Which table shows direct variation?",
    ["[[x]]: 2, 4, 6 → [[y]]: 5, 10, 15", "[[x]]: 2, 4, 6 → [[y]]: 5, 7, 9", "[[x]]: 1, 2, 3 → [[y]]: 4, 8, 13", "[[x]]: 0, 1, 2 → [[y]]: 3, 6, 9"],
    "[[y ÷ x]] is always 2.5, so [[y = 2.5x]]. The last table has [[y = 3]] at [[x = 0]], so it is not direct variation.", DV,
    ["Find [[y ÷ x]] for each pair.", "Only 5/2, 10/4, 15/6 all equal 2.5."]),
 bq("A car uses 3 gallons of gas to go 84 miles. Miles vary directly with gallons. Which equation models miles [[y]] for [[x]] gallons?",
    ["[[y = 28x]]", "[[y = 84x]]", "[[y = 3x]]", "[[y = (1/28)x]]"], "[[k = 84 ÷ 3 = 28]] miles per gallon, so [[y = 28x]].", DV,
    ["[[k = y ÷ x = 84 ÷ 3]].", "[[k = 28]]: [[y = 28x]]."]),
]

EXTRA_2 = [
 # A1.4.C
 bq("Which equation best represents the line of best fit for this scatter plot?" + FALL,
    ["[[y = −0.6x + 8]]", "[[y = 0.6x + 8]]", "[[y = −6x + 8]]", "[[y = −0.6x + 3]]"],
    "The data falls, starts near 8, and drops about 3 for every 5 across: slope [[−0.6]]. [[−6x]] drops far too fast.", FIT,
    ["The points fall: negative slope.", "Starts near [[(0, 8)]]: [[b ≈ 8]].", "Drops about 3 every 5: [[m ≈ −0.6]]."]),
 bq("The line of best fit [[y = 12x + 150]] models savings (dollars) after [[x]] months. Predict the savings after 7 months.",
    ["[[234]]", "[[84]]", "[[169]]", "[[1134]]"], "[[12(7) + 150 = 84 + 150 = 234]]. 84 forgets to add the 150.", "substitute [[x]] into the equation",
    ["Substitute: [[y = 12(7) + 150]].", "[[84 + 150 = 234]]."]),
 bq("A sunflower's height (cm) is modeled by [[y = 3.2x + 10]], where [[x]] is days. What does 3.2 mean?",
    ["The sunflower grows about 3.2 cm each day.", "The sunflower was 3.2 cm tall at the start.", "The sunflower grows 10 cm each day.", "After 3.2 days the sunflower is 10 cm tall."],
    "3.2 is the slope, the rate of change: cm per day. 10 is the starting height.", "slope = rate of change; [[y]]-intercept = starting value",
    ["3.2 multiplies [[x]] (days): it is the slope.", "Slope = cm per day."]),
 # A1.4.B
 bq("Which situation shows causation?",
    ["Number of songs downloaded and storage space used on a phone", "Hot cocoa sales and number of snowmen built",
     "Shoe size and spelling scores of children", "Number of lifeguards on duty and ice cream cones sold"],
    "Each download directly uses storage. The others rise together because of a third factor (cold weather, age, summer).", CAUSE,
    ["Ask: does one directly make the other happen?", "Downloading → uses storage."]),
 bq("The number of police officers in cities and the number of crimes have [[r = 0.89]]. Which conclusion is best?",
    ["There is a strong positive association, but police officers do not cause crime.", "More police officers cause more crime.",
     "There is a weak positive association.", "There is a strong negative association."],
    "0.89 is strong and positive. Bigger cities have more officers AND more crimes, so it is not causation.", CAUSE,
    ["0.89 is close to 1: strong positive.", "A third factor (city size) explains both: not causation."]),
 bq("Students' arm span and height have [[r = 0.95]]. Which statement is true?",
    ["There is a strong positive association.", "A longer arm span causes a person to be taller.", "There is a weak positive association.", "There is a strong negative association."],
    "0.95 is close to 1: strong and positive. A correlation alone does not prove causation.", R,
    ["Positive sign: both go up together.", "0.95 is close to 1: strong."]),
 # A1.4.A
 bq("Which correlation coefficient shows the STRONGEST negative correlation?", ["[[r = −0.91]]", "[[r = −0.42]]", "[[r = 0.95]]", "[[r = −0.08]]"],
    "Negative values: −0.91, −0.42, −0.08. Closest to −1 is [[−0.91]]. 0.95 is strong but positive.", R,
    ["Keep only the negative values.", "Closest to −1: [[−0.91]]."]),
 bq("A data set has [[r = −0.18]]. How is the association described?", ["weak negative", "strong negative", "weak positive", "strong positive"],
    "−0.18 is negative and close to 0: weak negative.", R, ["Negative sign: negative.", "0.18 is near 0: weak."]),
 bq("Which value of [[r]] best fits this scatter plot?" + SPREAD, ["[[r = 0.45]]", "[[r = −0.45]]", "[[r = 0.99]]", "[[r = −0.95]]"],
    "The points rise overall but are spread out: weak to moderate positive.", R, ["The trend rises: positive.", "The points are spread out: not close to 1."]),
 # A1.12.A
 bq("Which set of ordered pairs represents a function?",
    ["[[{(4, 1), (5, 1), (6, 1), (7, 1)}]]", "[[{(2, 3), (2, 4), (3, 5)}]]", "[[{(−1, 0), (0, −1), (−1, 1)}]]", "[[{(8, 2), (9, 3), (8, 4)}]]"],
    "Each input 4, 5, 6, 7 appears once. All outputs being 1 is fine. The others repeat an input.", FUNC,
    ["Look for an [[x]] that repeats with different [[y]]-values.", "Only the first set has no repeated [[x]]."]),
 bq("Which equation does NOT represent [[y]] as a function of [[x]]?", ["[[x = −2]]", "[[y = 7x]]", "[[y = −x + 1]]", "[[y = 0]]"],
    "[[x = −2]] is a vertical line: the input −2 has infinitely many outputs. [[y = 0]] is a function.", FUNC,
    ["Picture each graph.", "[[x = −2]] is vertical: it fails the vertical line test."]),
 bq("Does the graph show [[y]] as a function of [[x]]?" + grid(lines=[("h", -3)]),
    ["Yes, because each input [[x]] has exactly one output, [[−3]].", "No, because every output is the same.", "No, because the line is horizontal.", "Yes, because each [[y]] has one [[x]]."],
    "A horizontal line passes the vertical line test: every input gives the one output −3.", FUNC,
    ["Draw a vertical line through the graph.", "It touches the graph only once: a function."]),
 # A1.3.E
 bq("Which equation shifts [[f(x) = −x]] left 2 units and down 5 units?", ["[[y = −(x + 2) − 5]]", "[[y = −(x − 2) − 5]]", "[[y = −(x + 2) + 5]]", "[[y = −(x − 2) + 5]]"],
    "Left 2 is inside: [[(x + 2)]]. Down 5 is outside: [[− 5]].", SHIFT, ["Left 2 → [[(x + 2)]].", "Down 5 → [[− 5]]: [[−(x + 2) − 5]]."]),
 bq("[[f(x) = 5x]] and [[g(x) = f(x) + 3]]. Which statement is true?",
    ["[[g]] is [[f]] translated up 3, and the lines are parallel.", "[[g]] is [[f]] translated left 3.", "[[g]] is steeper than [[f]].", "[[g]] and [[f]] cross at [[(0, 3)]]."],
    "Adding 3 outside moves the graph up 3. The slope stays 5: parallel, so they never cross.", SHIFT, ["[[+ 3]] outside: up 3.", "Same slope: parallel."]),
 bq("Which transformation maps [[f(x) = 2x]] onto [[g(x) = 2x − 7]]?", ["a translation 7 units down", "a translation 7 units up", "a translation 7 units right", "making the line steeper"],
    "[[− 7]] outside the function moves every point down 7. The slope stays 2.", SHIFT, ["[[g(x) = f(x) − 7]].", "[[− 7]] outside: down 7."]),
 # A1.2.G
 bq("What are the equation and slope of the line on the grid?" + grid(lines=[("v", 5)]),
    ["[[x = 5]]; slope undefined", "[[y = 5]]; slope 0", "[[x = 5]]; slope 0", "[[y = 5]]; slope undefined"],
    "The line is vertical and crosses the [[x]]-axis at 5: [[x = 5]], slope undefined.", VH, ["Vertical line: [[x = ]] the number it crosses.", "Vertical: run is 0, slope undefined."]),
 bq("What is the equation of the line through [[(3, 8)]] and [[(3, −1)]]?", ["[[x = 3]]; slope undefined", "[[y = 3]]; slope 0", "[[x = 3]]; slope 0", "[[y = 8]]; slope 0"],
    "Both [[x]]-values are 3: a vertical line, [[x = 3]]. Run [[= 0]], so the slope is undefined.", VH, ["The [[x]]-values match: vertical.", "[[x = 3]], slope undefined."]),
 bq("The line [[x = −5]] is ______ to the [[x]]-axis.", ["perpendicular", "parallel", "the same line as", "neither parallel nor perpendicular"],
    "[[x = −5]] is vertical; the [[x]]-axis is horizontal. Vertical and horizontal lines are perpendicular.", VH, ["[[x = −5]] is vertical.", "Vertical ⟂ horizontal."]),
 # A1.2.F
 bq("Which line passes through [[(1, 2)]] and is perpendicular to the line on the grid?" + grid(lines=[(1 / 3, 1)]),
    ["[[y = −3x + 5]]", "[[y = 3x − 1]]", "[[y = −3x − 1]]", "[[y = −(1/3)x + 5]]"],
    "The line rises 1 for every 3 across: slope [[1/3]]. Perpendicular slope [[−3]]. [[2 = −3 + b]] gives [[b = 5]].", PERP,
    ["Read the slope: up 1, over 3 → [[m = 1/3]].", "Perpendicular slope: [[−3]].", "Use [[(1, 2)]]: [[2 = −3 + b]], [[b = 5]]."]),
 bq("A line passes through [[(−4, 1)]] and [[(2, −2)]]. Which equation is perpendicular to it?",
    ["[[y = 2x − 3]]", "[[y = −(1/2)x − 3]]", "[[y = −2x − 3]]", "[[y = (1/2)x − 3]]"],
    "Slope [[= (−2 − 1) ÷ (2 − (−4)) = −3/6 = −1/2]]. The opposite reciprocal is [[2]].", PERP, ["Slope: [[−3 ÷ 6 = −1/2]].", "Flip and change the sign: [[2]]."]),
 bq("What is the slope of a line perpendicular to [[5x − 2y = 6]]?", ["[[−2/5]]", "[[5/2]]", "[[2/5]]", "[[−5/2]]"],
    "[[−2y = −5x + 6]] → [[y = (5/2)x − 3]], slope [[5/2]]. The opposite reciprocal is [[−2/5]].", PERP,
    ["[[y = (5/2)x − 3]].", "Flip and change the sign: [[−2/5]]."]),
 # A1.2.E
 bq("Which line passes through [[(−2, 5)]] and is parallel to [[y = 3x + 1]]?", ["[[y = 3x + 11]]", "[[y = −3x − 1]]", "[[y = 3x + 1]]", "[[y = 3x − 11]]"],
    "Same slope 3. [[5 = 3(−2) + b = −6 + b]] gives [[b = 11]].", PAR, ["Parallel: slope 3.", "Use [[(−2, 5)]]: [[5 = −6 + b]], [[b = 11]]."]),
 bq("Which line is parallel to [[3x + y = 4]]?", ["[[y = −3x − 8]]", "[[y = 3x + 4]]", "[[y = (1/3)x + 4]]", "[[y = −(1/3)x − 8]]"],
    "[[y = −3x + 4]] has slope [[−3]]. [[y = −3x − 8]] has the same slope and a different intercept.", PAR, ["Rewrite: [[y = −3x + 4]].", "Same slope [[−3]]: [[y = −3x − 8]]."]),
 bq("A line passes through [[(0, 6)]] and is parallel to the line through [[(−1, 4)]] and [[(2, −2)]]. What is its equation?",
    ["[[y = −2x + 6]]", "[[y = 2x + 6]]", "[[y = −(1/2)x + 6]]", "[[y = −2x + 4]]"],
    "Slope [[(−2 − 4) ÷ (2 − (−1)) = −6/3 = −2]]. It passes through [[(0, 6)]], so [[b = 6]].", PAR, ["Slope: [[−6 ÷ 3 = −2]].", "[[(0, 6)]] is the [[y]]-intercept: [[y = −2x + 6]]."]),
 # A1.2.D
 bq("[[y]] varies directly with [[x]], and [[y = −20]] when [[x = 5]]. Find [[y]] when [[x = −3]].", ["[[12]]", "[[−12]]", "[[−18]]", "[[3]]"],
    "[[k = −20 ÷ 5 = −4]], so [[y = −4(−3) = 12]].", DV, ["[[k = −20 ÷ 5 = −4]].", "[[y = −4(−3) = 12]]."]),
 bq("Club A tickets: 2 → $17, 4 → $34, 6 → $51. Club B charges [[y = 9x]] for [[x]] tickets. Which club costs less per ticket?",
    ["Club A: $8.50 per ticket vs. Club B's $9", "Club B: $9 per ticket vs. Club A's $8.50", "Club A: $17 per ticket", "They cost the same"],
    "Club A: [[17 ÷ 2 = 8.5]] per ticket. Club B: 9. [[8.5 < 9]].", DV, ["Club A: [[k = 17 ÷ 2 = 8.5]].", "Club B: [[k = 9]], which is more."]),
 bq("Which equation shows direct variation?", ["[[y = −(2/5)x]]", "[[y = 2x + 5]]", "[[y = 5]]", "[[x + y = 5]]"],
    "Direct variation is [[y = kx]] with no added constant: [[y = −(2/5)x]], [[k = −2/5]].", DV, ["Look for [[y = kx]] (through the origin).", "[[y = 2x + 5]] adds 5: not direct variation."]),
]

SKILLS = ["A1.4.C Line of best fit", "A1.4.B Correlation vs. causation", "A1.4.A Correlation coefficient", "A1.12.A Functions",
          "A1.3.E Transformations", "A1.2.G Vertical and horizontal lines", "A1.2.F Perpendicular lines", "A1.2.E Parallel lines", "A1.2.D Direct variation"]
REF = ["<b>Best fit:</b> falling data → negative slope; rising → positive. Slope = rate, [[y]]-intercept = start.",
       "<b>r:</b> near 1 or −1 = strong, near 0 = weak. Correlation is NOT causation.",
       "<b>Function:</b> each [[x]] has exactly one [[y]]. Vertical lines are not functions.",
       "<b>Shifts:</b> [[f(x − h) + k]] → right [[h]], up [[k]]. Same slope.",
       "<b>Lines:</b> [[x = a]] vertical (undefined slope), [[y = b]] horizontal (slope 0).",
       "<b>Parallel:</b> same slope. <b>Perpendicular:</b> flip and change the sign.",
       "<b>Direct variation:</b> [[y = kx]], [[k = y ÷ x]]."]
DESMOS = [  # one per skill, in SKILLS order
 "Scatter plot: + → table, type the points as x₁ and y₁, then [[y₁ ~ mx₁ + b]] and compare m and b with the choices. "
 "Prediction: type the expression, such as [[−1.5(6) + 20]]. Meaning: slope = rate, b = the start.",
 "No Desmos needed. Ask: does one directly make the other happen? If a third factor (weather, city size) drives both, it is not causation.",
 "The sign is the direction; the size is the strength (near 1 strong, near 0 weak). In Desmos, [[y₁ ~ mx₁ + b]] on a table also shows r.",
 "Type the relation (such as [[x = 4]] or [[x = y^2]]), then a vertical line [[x = a]]. Two hits = not a function. "
 "Ordered pairs: look for an x that repeats with different y-values.",
 "Type the parent line and each choice. Click [[(0, 0)]] on the parent and see where it lands: inside [[(x − h)]] moves right, outside [[+ k]] moves up.",
 "Type [[x = a]] (vertical, slope undefined) or [[y = b]] (horizontal, slope 0) and compare it with the picture or the two points.",
 "Type the line and the point, then [[y = (new slope)x + b]]; add the slider for b and drag until the line hits the point. "
 "Perpendicular slopes multiply to −1.",
 "Type the given line as it is (Desmos graphs [[6x + 3y = 9]]), the point, and each choice. The parallel one never meets it and passes through the point.",
 "Make a table of the points, then [[y₁ ~ kx₁]] gives k. Or type [[y = kx]] and check that the points sit on it.",
]
HDR = "ALGEBRA I • FALL SEMESTER EXAM REVIEW • {}"
TOP = "<b>SEMESTER EXAM</b> Review: Data, Functions, and Linear Equations"


def check():
    """The keyed answers are right (slopes, intercepts, predictions, direct variation)."""
    slope = lambda p, q: F(q[1] - p[1], q[0] - p[0])
    perp = lambda m: -1 / F(m)
    assert -F(3, 2) * 6 + 20 == 11 and F(7, 2) * 8 + 40 == 68                               # best-fit predictions
    assert perp(2) == F(-1, 2) and F(-1, 2) * 4 + 3 == 1                                    # in class perpendicular through (4, 1)
    assert perp(slope((-1, 2), (3, 8))) == F(-2, 3) and perp(F(-2, 5)) == F(5, 2)
    assert F(-6, 3) == -2 and -2 * 2 + 3 == -1 and slope((0, 1), (3, 3)) == F(2, 3)          # parallel
    assert F(8, 2) == 4                                                                      # 8x − 2y = 6 → slope 4
    assert F(18, 3) * 10 == 60 and F(36, 3) == F(60, 5) == F(96, 8) == 12 and F(72, 6) == 12  # direct variation
    assert perp(-1) == 1 and 1 * 2 + 3 == 5                                                  # at home perpendicular through (2, 5)
    assert perp(slope((-2, 1), (4, 5))) == F(-3, 2) and perp(F(3, 4)) == F(-4, 3)
    assert F(-10, 5) == -2 and -2 * -3 - 2 == 4 and slope((0, 4), (1, 1)) == -3 and slope((1, 1), (3, 9)) == 4
    assert F(35) / F(10, 4) == 14 and F(30, 2) == F(75, 5) == F(135, 9) == 15 and F(-12, 4) == -3
    assert 1.5 * 0 + 1 == 1 and -0.75 * 8 + 12 == 6 and 12 * 7 + 150 == 234                 # extra: best fit
    assert perp(3) == F(-1, 3) and F(-1, 3) * -3 + 1 == 2 and perp(slope((2, -1), (6, 7))) == F(-1, 2) and perp(F(-4, 3)) == F(3, 4)
    assert F(1, 2) * 4 + 1 == 3 and slope((0, 0), (4, 3)) == F(3, 4) and F(-6, 3) == -2   # extra 1 parallel
    assert F(28, 4) * 9 == 63 and F(5, 2) == F(10, 4) == F(15, 6) and F(84, 3) == 28        # extra 1 direct variation
    assert perp(F(1, 3)) == -3 and -3 * 1 + 5 == 2 and perp(slope((-4, 1), (2, -2))) == 2 and perp(F(5, 2)) == F(-2, 5)
    assert 3 * -2 + 11 == 5 and slope((-1, 4), (2, -2)) == -2                               # extra 2 parallel
    assert F(-20, 5) * -3 == 12 and F(17, 2) == F(34, 4) == F(51, 6) == F(17, 2)            # extra 2 direct variation
    assert len(DESMOS) == len(SKILLS)
    for qs in (IN_CLASS, AT_HOME, EXTRA_1, EXTRA_2):
        assert len(qs) == 27 and all(len(set(q["choices"])) == 4 for q in qs)


def build(qs, slug, label, intro, out=DIR, sub=".", page="semester-exam-review", pdf="Semester-Review", hdr=HDR, top=TOP,
          skills=SKILLS, ref=REF, per=3, name="Semester Exam Review", eyebrow="Algebra I · Fall Semester Exam Review", work=True, desmos=None):
    """Online pages (general / 504 / IEP) in out/, printed sheets + keys + steps key in out/sub. Items come in groups of `per` per skill.
    Online page names must differ from the PDF names beyond case: sheet() writes a temp .html and Windows ignores case."""
    if desmos:  # a Desmos method per skill: online Hint button, printed sheets, steps key
        qs = [{**q, "hint": desmos[i // per]} for i, q in enumerate(qs)]
    tag = "sem"
    L.ACC[tag] = {"ref": [L.plain(r) for r in ref]}
    L.OUT = out
    out.mkdir(exist_ok=True)
    B.exit_pages(tag, qs, f"{page}-{slug}.html", f"{name} · {label}", f"{eyebrow} · {label}", f"{name}: {label}", intro, "homework")
    items = [dict(num=k, q=q["q"], choices=L.print_order(q["choices"], (k + 1) % 4), letters="FGHJ" if k % 2 == 0 else "ABCD",
                  answer=q["choices"][0], why=q["why"], tip=L.plain(q["formula"]), frames=None, hint=q.get("hint")) for k, q in enumerate(qs, 1)]
    base = f"{pdf}-{label.replace(' ', '-')}"
    for kind in (None, "504", "IEP"):
        for key in (False, True):
            fname = f"{base}{f'-{kind}' if kind else ''}{'-ANSWER-KEY' if key else ''}"
            L.sheet(fname, sub, tag, items, key, kind, hdr.format(label.upper()), top, work=work)
            print(fname)
    steps = [dict(num=k, q=q["q"], choices=None, letters="", answer="Answer: " + q["choices"][0], tip=None, frames=None,
                  why=f"<b>{skills[(k - 1) // per]}</b><br><b>Steps to solve:</b>" + "".join(f"<br>{j}. {t}" for j, t in enumerate(q["steps"], 1))
                      + f"<br><b>Tip:</b> {q['formula']}" + (f"<br><b>Desmos:</b> {q['hint']}" if q.get("hint") else "")
                      + f"<br><b>Why:</b> {q['why']}") for k, q in enumerate(qs, 1)]
    L.sheet(f"{base}-Steps-ANSWER-KEY", sub, tag, steps, True, None, hdr.format(label.upper() + " • STEPS TO SOLVE"), top)
    print(f"{base}-Steps-ANSWER-KEY")


if __name__ == "__main__":
    check()
    build(IN_CLASS, "in-class", "In Class", "Work with your group on paper first, then pick your answer. You see right away if it is correct and how to solve it.", desmos=DESMOS)
    build(AT_HOME, "at-home", "At Home", "Homework: work each question on paper first, then pick your answer. You see right away if it is correct and how to solve it.", desmos=DESMOS)
    for i, qs in ((1, EXTRA_1), (2, EXTRA_2)):
        build(qs, f"extra-{i}", f"Extra Practice {i}", "Extra practice for the exam: show your work on paper for each question, then pick your answer. "
              "You see right away if it is correct and how to solve it.", desmos=DESMOS)
