"""Module 3 Topic 2 test review (review Tue Jan 12, test Wed Jan 13, 2027 per the collaborative planning guide).
Two 18-item reviews (in class + at home), 3 items for each of the 6 skills on the End of Topic 2 Assessment:
A1.2.I write systems, A1.3.F/G solve by graphing, A1.5.C solve algebraically, A1.5.C word problems,
A1.2.H/A1.3.D linear inequalities, A1.3.H systems of inequalities. Skill-based, new numbers: the test is never copied.
Online pages in Module 3 topic 2 (+ IEP / Section 504), printed sheets + keys + steps keys in Module 3 topic 2/REVIEW.
Run:  python scripts/make_m3t2_review.py   then lock the keys with lock_keys.py before committing."""
from fractions import Fraction as F
import make_m3t1_lessons as L
import make_semester_review as S

bq, grid = L.bq, S.grid
WRITE = "name the variables, then write one equation for each fact: start value + rate · [[x]], or total count and total value"
GRAPH = "the solution is the point where the lines cross; it makes BOTH equations true"
ALG = "substitution: replace one variable; elimination: add the equations so one variable cancels"
WORD = "write two equations, solve, then answer the question with units; break even: cost = income"
INEQ = "[[<]] or [[>]]: dashed line; [[≤]] or [[≥]]: solid. [[y >]]: shade above; [[y <]]: shade below. Test a point."
SYS = "a solution must make EVERY inequality true; points on a dashed line do not count"

IN_CLASS = [
 # A1.2.I write a system
 bq("Gym A charges a $25 joining fee plus $15 per month. Gym B charges $10 to join plus $20 per month. Which system gives the total cost [[y]] after [[x]] months?",
    ["[[y = 15x + 25]] and [[y = 20x + 10]]", "[[y = 25x + 15]] and [[y = 10x + 20]]", "[[y = 15x + 10]] and [[y = 20x + 25]]", "[[y = 25x + 15]] and [[y = 20x + 10]]"],
    "The monthly charge multiplies [[x]]; the joining fee is the starting value. Gym A: [[15x + 25]]. Gym B: [[20x + 10]].", WRITE,
    ["Rate per month goes with [[x]].", "One-time fee is the constant.", "[[y = 15x + 25]], [[y = 20x + 10]]."]),
 bq("Line f: [[x]] = 0, 1, 2, 3 and [[y]] = 3, 5, 7, 9. Line g: [[x]] = 0, 2, 4, 6 and [[y]] = 8, 7, 6, 5. Which system represents lines f and g?",
    ["[[y = 2x + 3]] and [[y = −(1/2)x + 8]]", "[[y = 3x + 2]] and [[y = 8x − 1/2]]", "[[y = 2x + 3]] and [[y = −2x + 8]]", "[[y = (1/2)x + 3]] and [[y = −(1/2)x + 8]]"],
    "f rises 2 for each 1: slope 2, starts at 3. g drops 1 for each 2: slope [[−1/2]], starts at 8.", "slope = change in [[y]] ÷ change in [[x]]; [[b]] = [[y]] when [[x = 0]]",
    ["f: slope [[2 ÷ 1 = 2]], [[b = 3]].", "g: slope [[−1 ÷ 2 = −1/2]], [[b = 8]]."]),
 bq("The school sold 40 tickets. Adult tickets cost $8 and student tickets $5, for $260 in all. With [[x]] adult and [[y]] student tickets, which system fits?",
    ["[[x + y = 40]] and [[8x + 5y = 260]]", "[[x + y = 260]] and [[8x + 5y = 40]]", "[[x + y = 40]] and [[5x + 8y = 260]]", "[[8x + y = 40]] and [[x + 5y = 260]]"],
    "Count: [[x + y = 40]]. Money: $8 for each adult ticket [[x]], $5 for each student ticket [[y]]: [[8x + 5y = 260]].", WRITE,
    ["Number of tickets: [[x + y = 40]].", "Value: [[8x + 5y = 260]]."]),
 # A1.3.F/G graphing
 bq("What is the solution of the system graphed below?" + grid(lines=[(1, 1), (-2, 7)]), ["[[(2, 3)]]", "[[(3, 2)]]", "[[(0, 1)]]", "[[(0, 7)]]"],
    "The lines cross at [[(2, 3)]]. Check: [[3 = 2 + 1]] and [[3 = −2(2) + 7]].", GRAPH,
    ["Find where the lines cross.", "Read [[x]] first, then [[y]]: [[(2, 3)]].", "Check it in both equations."]),
 bq("Plan A costs [[y = 10x + 20]] and Plan B costs [[y = 15x]] for [[x]] months. The graphs cross at [[(4, 60)]]. What does this point mean?",
    ["After 4 months, both plans cost $60.", "Plan A costs $4 and Plan B costs $60.", "Both plans cost $4 per month.", "After 60 months, both plans cost $4."],
    "At the intersection the [[x]] (months) and the [[y]] (cost) are the same for both plans: 4 months, $60.", GRAPH,
    ["[[x = 4]] is months, [[y = 60]] is dollars.", "Same point on both lines: same cost at the same time."]),
 bq("The system [[2x + y = 4]] and [[x − y = 5]] is graphed. What is the solution?" + grid(lines=[(-2, 4), (1, -5)]),
    ["[[(3, −2)]]", "[[(−2, 3)]]", "[[(0, 4)]]", "[[(5, 0)]]"],
    "The lines cross at [[(3, −2)]]. Check: [[2(3) + (−2) = 4]] and [[3 − (−2) = 5]].", GRAPH,
    ["Rewrite: [[y = −2x + 4]] and [[y = x − 5]].", "They cross at [[(3, −2)]].", "Check in both equations."]),
 # A1.5.C algebra
 bq("What is the value of [[y]] in the solution of [[y = 3x − 2]] and [[y = −x + 6]]?", ["[[4]]", "[[2]]", "[[10]]", "[[−8]]"],
    "Set equal: [[3x − 2 = −x + 6]] → [[4x = 8]] → [[x = 2]]. Then [[y = 3(2) − 2 = 4]]. 2 is the [[x]]-value.", ALG,
    ["[[3x − 2 = −x + 6]].", "[[4x = 8]], [[x = 2]].", "[[y = 3(2) − 2 = 4]]."]),
 bq("Solve: [[2x + 3y = 12]] and [[4x − 3y = 6]].", ["[[(3, 2)]]", "[[(2, 3)]]", "[[(3, −2)]]", "[[(−3, 6)]]"],
    "Add the equations: [[6x = 18]], [[x = 3]]. Then [[2(3) + 3y = 12]] → [[y = 2]].", ALG,
    ["Add: the [[y]]-terms cancel, [[6x = 18]].", "[[x = 3]].", "[[6 + 3y = 12]] → [[y = 2]]."]),
 bq("Solve: [[x = 2y + 1]] and [[3x − 4y = 9]].", ["[[(7, 3)]]", "[[(3, 7)]]", "[[(5, 2)]]", "[[(1, 0)]]"],
    "Substitute: [[3(2y + 1) − 4y = 9]] → [[2y + 3 = 9]] → [[y = 3]], [[x = 7]].", ALG,
    ["Substitute [[2y + 1]] for [[x]].", "[[6y + 3 − 4y = 9]] → [[y = 3]].", "[[x = 2(3) + 1 = 7]]."]),
 # A1.5.C word problems
 bq("30 people paid $300 for museum tickets: $12 per adult and $7 per child. How many adults and children went?",
    ["18 adults, 12 children", "12 adults, 18 children", "15 adults, 15 children", "20 adults, 10 children"],
    "[[a + c = 30]], [[12a + 7c = 300]]. Substitute [[c = 30 − a]]: [[5a + 210 = 300]] → [[a = 18]], [[c = 12]].", WORD,
    ["[[a + c = 30]] and [[12a + 7c = 300]].", "[[12a + 7(30 − a) = 300]] → [[5a = 90]].", "[[a = 18]], [[c = 12]]."]),
 bq("A club pays $180 to set up plus $4 per mug, and sells each mug for $10. How many mugs must it sell to break even?", ["[[30]]", "[[18]]", "[[45]]", "[[13]]"],
    "Cost [[= 180 + 4x]], income [[= 10x]]. [[10x = 180 + 4x]] → [[6x = 180]] → [[x = 30]]. 45 divides by 4 only.", WORD,
    ["Cost: [[180 + 4x]]. Income: [[10x]].", "[[10x = 180 + 4x]] → [[x = 30]]."]),
 bq("Dance studio A charges $45 plus $5 per class. Studio B charges $8 per class. After how many classes do they cost the same?", ["[[15]]", "[[9]]", "[[5]]", "[[45]]"],
    "[[45 + 5x = 8x]] → [[45 = 3x]] → [[x = 15]] classes (both $120).", WORD, ["[[45 + 5x = 8x]].", "[[3x = 45]], [[x = 15]]."]),
 # A1.2.H / A1.3.D inequalities
 bq("A bakery has at most 240 minutes. A muffin batch takes 2 minutes and a cake takes 15 minutes. Which inequality models [[x]] muffin batches and [[y]] cakes?",
    ["[[2x + 15y ≤ 240]]", "[[2x + 15y ≥ 240]]", "[[15x + 2y ≤ 240]]", "[[x + y ≤ 240]]"],
    "Time used: [[2x + 15y]]. \"At most\" means [[≤]].", "\"at most\" → [[≤]]; \"at least\" → [[≥]]",
    ["Minutes: [[2x + 15y]].", "At most 240: [[≤ 240]]."]),
 bq("Which ordered pair is a solution of [[3x + 2y ≤ 12]]?", ["[[(2, 1)]]", "[[(4, 1)]]", "[[(0, 7)]]", "[[(5, 0)]]"],
    "[[3(2) + 2(1) = 8 ≤ 12]]. The others give 14, 14 and 15.", INEQ, ["Substitute each point.", "[[(2, 1)]]: [[8 ≤ 12]] ✓."]),
 bq("How does the graph of [[y > 2x − 1]] look?", ["dashed line, shaded above", "solid line, shaded above", "dashed line, shaded below", "solid line, shaded below"],
    "[[>]] does not include the line: dashed. [[y >]] shades above.", INEQ, ["[[>]]: dashed.", "[[y >]]: shade above."]),
 # A1.3.H systems of inequalities
 bq("Which point is in the solution set of [[y ≥ x + 1]] and [[y < −x + 5]]?", ["[[(0, 3)]]", "[[(3, 1)]]", "[[(2, 3)]]", "[[(0, 6)]]"],
    "[[(0, 3)]]: [[3 ≥ 1]] ✓ and [[3 < 5]] ✓. [[(2, 3)]] lands on the dashed line ([[3 < 3]] is false).", SYS,
    ["Test the point in both inequalities.", "[[(0, 3)]] works in both."]),
 bq("Which describes the boundary lines of [[y ≤ 2x + 3]] and [[y > −x]]?",
    ["[[y = 2x + 3]] solid; [[y = −x]] dashed", "[[y = 2x + 3]] dashed; [[y = −x]] solid", "both solid", "both dashed"],
    "[[≤]] includes the line (solid); [[>]] does not (dashed).", INEQ, ["[[≤]]: solid.", "[[>]]: dashed."]),
 bq("A theater sells at most 50 tickets: [[x]] student tickets at $6 and [[y]] adult tickets at $10, and needs at least $360: [[x + y ≤ 50]], [[6x + 10y ≥ 360]]. Which combination works?",
    ["20 student, 30 adult", "40 student, 5 adult", "30 student, 25 adult", "10 student, 20 adult"],
    "[[20 + 30 = 50 ≤ 50]] ✓ and [[6(20) + 10(30) = 420 ≥ 360]] ✓. 30 + 25 is too many tickets; the others make too little money.", SYS,
    ["Check the ticket count.", "Check the money.", "Only 20 and 30 pass both."]),
]

AT_HOME = [
 # A1.2.I
 bq("Taxi A charges $3 plus $2 per mile. Taxi B charges $5 plus $1.50 per mile. Which system gives the cost [[y]] for [[x]] miles?",
    ["[[y = 2x + 3]] and [[y = 1.5x + 5]]", "[[y = 3x + 2]] and [[y = 5x + 1.5]]", "[[y = 2x + 5]] and [[y = 1.5x + 3]]", "[[y = 5x + 3]] and [[y = 2x + 1.5]]"],
    "Per-mile cost multiplies [[x]]; the flat fee is the constant.", WRITE, ["A: [[2x + 3]].", "B: [[1.5x + 5]]."]),
 bq("Line f: [[x]] = −1, 0, 1, 2 and [[y]] = 1, 4, 7, 10. Line g: [[x]] = 0, 3, 6 and [[y]] = 2, 0, −2. Which system represents f and g?",
    ["[[y = 3x + 4]] and [[y = −(2/3)x + 2]]", "[[y = 3x + 1]] and [[y = −(2/3)x + 2]]", "[[y = 3x + 4]] and [[y = −(3/2)x + 2]]", "[[y = 4x + 3]] and [[y = 2x − 2/3]]"],
    "f: up 3 for each 1, [[y = 4]] at [[x = 0]]. g: down 2 for each 3, [[y = 2]] at [[x = 0]].", "slope = change in [[y]] ÷ change in [[x]]; [[b]] = [[y]] when [[x = 0]]",
    ["f: slope 3, [[b = 4]].", "g: slope [[−2/3]], [[b = 2]]."]),
 bq("Maya has 25 coins, all dimes ([[d]]) and quarters ([[q]]), worth $4.00. Which system fits?",
    ["[[d + q = 25]] and [[0.10d + 0.25q = 4.00]]", "[[d + q = 4]] and [[0.10d + 0.25q = 25]]", "[[d + q = 25]] and [[0.25d + 0.10q = 4.00]]", "[[0.10d + q = 25]] and [[d + 0.25q = 4]]"],
    "Count: [[d + q = 25]]. Value: 10¢ per dime, 25¢ per quarter: [[0.10d + 0.25q = 4.00]].", WRITE, ["Count: [[d + q = 25]].", "Value: [[0.10d + 0.25q = 4.00]]."]),
 # A1.3.F/G
 bq("What is the solution of the system graphed below?" + grid(lines=[(-1, 4), (2, -2)]), ["[[(2, 2)]]", "[[(4, 0)]]", "[[(0, 4)]]", "[[(1, 0)]]"],
    "The lines cross at [[(2, 2)]]. Check: [[2 = −2 + 4]] and [[2 = 2(2) − 2]].", GRAPH, ["Find where the lines cross.", "[[(2, 2)]]: check in both."]),
 bq("Ana's savings are [[y = 20x + 50]] and Ben's are [[y = 30x]] after [[x]] weeks. The graphs cross at [[(5, 150)]]. What does this mean?",
    ["After 5 weeks, both have saved $150.", "Ana saves $5 and Ben saves $150.", "Both save $5 each week.", "After 150 weeks, both have $5."],
    "At the intersection the weeks and the dollars match: 5 weeks, $150.", GRAPH, ["[[x = 5]] weeks, [[y = 150]] dollars.", "Same point on both lines."]),
 bq("The system [[x + y = 2]] and [[3x − y = 10]] is graphed. What is the solution?" + grid(lines=[(-1, 2), (3, -10)]),
    ["[[(3, −1)]]", "[[(−1, 3)]]", "[[(2, 0)]]", "[[(0, −10)]]"],
    "The lines cross at [[(3, −1)]]. Check: [[3 + (−1) = 2]] and [[9 − (−1) = 10]].", GRAPH,
    ["Rewrite: [[y = −x + 2]] and [[y = 3x − 10]].", "They cross at [[(3, −1)]]."]),
 # A1.5.C
 bq("What is the value of [[x]] in the solution of [[y = 2x + 5]] and [[y = −3x − 5]]?", ["[[−2]]", "[[2]]", "[[1]]", "[[0]]"],
    "[[2x + 5 = −3x − 5]] → [[5x = −10]] → [[x = −2]] (and [[y = 1]]).", ALG, ["[[2x + 5 = −3x − 5]].", "[[5x = −10]], [[x = −2]]."]),
 bq("Solve: [[3x + 2y = 7]] and [[5x − 2y = 9]].", ["[[(2, 1/2)]]", "[[(2, 1)]]", "[[(1, 2)]]", "[[(2, −1/2)]]"],
    "Add: [[8x = 16]], [[x = 2]]. Then [[6 + 2y = 7]] → [[y = 1/2]].", ALG, ["Add: [[8x = 16]].", "[[x = 2]].", "[[6 + 2y = 7]] → [[y = 1/2]]."]),
 bq("Solve: [[y = x − 4]] and [[2x + 3y = 18]].", ["[[(6, 2)]]", "[[(2, 6)]]", "[[(6, −2)]]", "[[(9, 0)]]"],
    "[[2x + 3(x − 4) = 18]] → [[5x − 12 = 18]] → [[x = 6]], [[y = 2]].", ALG, ["Substitute [[x − 4]] for [[y]].", "[[5x = 30]], [[x = 6]].", "[[y = 6 − 4 = 2]]."]),
 # A1.5.C word problems
 bq("40 tickets were sold for $270: student tickets $4 and adult tickets $9. How many of each?",
    ["18 student, 22 adult", "22 student, 18 adult", "20 student, 20 adult", "30 student, 10 adult"],
    "[[s + a = 40]], [[4s + 9a = 270]]. [[4(40 − a) + 9a = 270]] → [[5a = 110]] → [[a = 22]], [[s = 18]].", WORD,
    ["[[s + a = 40]] and [[4s + 9a = 270]].", "[[160 + 5a = 270]] → [[a = 22]].", "[[s = 18]]."]),
 bq("A bakery spends $120 to set up plus $3 per box of cookies and sells each box for $8. How many boxes to break even?", ["[[24]]", "[[40]]", "[[15]]", "[[11]]"],
    "[[8x = 120 + 3x]] → [[5x = 120]] → [[x = 24]]. 40 divides by 3 only.", WORD, ["Cost [[120 + 3x]], income [[8x]].", "[[5x = 120]], [[x = 24]]."]),
 bq("Pool A charges $36 plus $6 per visit. Pool B charges $10 per visit. After how many visits do they cost the same?", ["[[9]]", "[[6]]", "[[4]]", "[[36]]"],
    "[[36 + 6x = 10x]] → [[4x = 36]] → [[x = 9]] visits (both $90).", WORD, ["[[36 + 6x = 10x]].", "[[4x = 36]], [[x = 9]]."]),
 # A1.2.H / A1.3.D
 bq("Notebooks cost $3 and pens cost $2. Jo can spend at most $30. Which inequality models [[x]] notebooks and [[y]] pens?",
    ["[[3x + 2y ≤ 30]]", "[[3x + 2y ≥ 30]]", "[[2x + 3y ≤ 30]]", "[[x + y ≤ 30]]"],
    "Cost: [[3x + 2y]]. \"At most\" means [[≤]].", "\"at most\" → [[≤]]; \"at least\" → [[≥]]", ["Cost: [[3x + 2y]].", "At most: [[≤ 30]]."]),
 bq("Which ordered pair is a solution of [[2x − y > 4]]?", ["[[(4, 1)]]", "[[(2, 0)]]", "[[(0, −3)]]", "[[(1, −1)]]"],
    "[[2(4) − 1 = 7 > 4]] ✓. [[(2, 0)]] gives [[4 > 4]], which is false.", INEQ, ["Substitute each point.", "[[(4, 1)]]: [[7 > 4]] ✓."]),
 bq("How does the graph of [[y ≤ −3x + 2]] look?", ["solid line, shaded below", "dashed line, shaded below", "solid line, shaded above", "dashed line, shaded above"],
    "[[≤]] includes the line: solid. [[y ≤]] shades below.", INEQ, ["[[≤]]: solid.", "[[y ≤]]: shade below."]),
 # A1.3.H
 bq("Which point is in the solution set of [[y > 2x − 3]] and [[y ≤ −x + 4]]?", ["[[(0, 0)]]", "[[(3, 2)]]", "[[(1, 4)]]", "[[(−1, −6)]]"],
    "[[(0, 0)]]: [[0 > −3]] ✓ and [[0 ≤ 4]] ✓. Each other point fails one inequality.", SYS, ["Test in both inequalities.", "[[(0, 0)]] works in both."]),
 bq("Which describes the graph of [[y < (1/2)x + 1]] and [[y ≥ −2x]]?",
    ["first dashed and shaded below; second solid and shaded above", "first solid and shaded below; second dashed and shaded above",
     "first dashed and shaded above; second solid and shaded below", "both solid and shaded above"],
    "[[<]]: dashed, below. [[≥]]: solid, above.", INEQ, ["[[y <]]: dashed, below.", "[[y ≥]]: solid, above."]),
 bq("Kai babysits ([[x]] hours, $12/h) and tutors ([[y]] hours, $15/h). He works at most 15 hours and wants at least $200: [[x + y ≤ 15]], [[12x + 15y ≥ 200]]. Which plan works?",
    ["5 h babysitting, 10 h tutoring", "10 h babysitting, 3 h tutoring", "8 h babysitting, 8 h tutoring", "12 h babysitting, 2 h tutoring"],
    "[[5 + 10 = 15 ≤ 15]] ✓ and [[60 + 150 = 210 ≥ 200]] ✓. 8 + 8 is too many hours; the others earn too little.", SYS,
    ["Check the hours.", "Check the money.", "Only 5 and 10 pass both."]),
]

SKILLS = ["A1.2.I Write a system", "A1.3.F/G Solve by graphing", "A1.5.C Solve with algebra", "A1.5.C Word problems",
          "A1.2.H/A1.3.D Linear inequalities", "A1.3.H Systems of inequalities"]
REF = ["<b>Write a system:</b> one equation per fact: start + rate · [[x]], or count and value.",
       "<b>Graphing:</b> the solution is where the lines cross. Check it in both equations.",
       "<b>Algebra:</b> substitute one equation into the other, or add them so a variable cancels.",
       "<b>Break even:</b> cost = income.",
       "<b>Inequalities:</b> [[<]] [[>]] dashed, [[≤]] [[≥]] solid; [[y >]] shade above, [[y <]] below.",
       "<b>Systems of inequalities:</b> the point must work in EVERY inequality."]


def check():
    """Keyed answers satisfy their systems; every distractor point/plan in the inequality items really fails."""
    assert 2 + 1 == 3 and -2 * 2 + 7 == 3 and 2 * 3 - 2 == 4 and 3 - (-2) == 5            # graphs (2, 3), (3, −2)
    assert 3 * 2 - 2 == -2 + 6 == 4 and 2 * 3 + 3 * 2 == 12 and 4 * 3 - 3 * 2 == 6 and 7 == 2 * 3 + 1 and 3 * 7 - 4 * 3 == 9
    assert 18 + 12 == 30 and 12 * 18 + 7 * 12 == 300 and 10 * 30 == 180 + 4 * 30 and 45 + 5 * 15 == 8 * 15
    sol = lambda p: 3 * p[0] + 2 * p[1] <= 12
    assert sol((2, 1)) and not any(map(sol, [(4, 1), (0, 7), (5, 0)]))
    s1 = lambda p: p[1] >= p[0] + 1 and p[1] < -p[0] + 5
    assert s1((0, 3)) and not any(map(s1, [(3, 1), (2, 3), (0, 6)]))
    t = lambda p: p[0] + p[1] <= 50 and 6 * p[0] + 10 * p[1] >= 360
    assert t((20, 30)) and not any(map(t, [(40, 5), (30, 25), (10, 20)]))
    assert -2 + 4 == 2 * 2 - 2 == 2 and 3 + (-1) == 2 and 9 - (-1) == 10 and 2 * -2 + 5 == -3 * -2 - 5 == 1
    assert 3 * 2 + 2 * F(1, 2) == 7 and 5 * 2 - 2 * F(1, 2) == 9 and 6 - 4 == 2 and 2 * 6 + 3 * 2 == 18
    assert 18 + 22 == 40 and 4 * 18 + 9 * 22 == 270 and 8 * 24 == 120 + 3 * 24 and 36 + 6 * 9 == 10 * 9
    i2 = lambda p: 2 * p[0] - p[1] > 4
    assert i2((4, 1)) and not any(map(i2, [(2, 0), (0, -3), (1, -1)]))
    s2 = lambda p: p[1] > 2 * p[0] - 3 and p[1] <= -p[0] + 4
    assert s2((0, 0)) and not any(map(s2, [(3, 2), (1, 4), (-1, -6)]))
    k = lambda p: p[0] + p[1] <= 15 and 12 * p[0] + 15 * p[1] >= 200
    assert k((5, 10)) and not any(map(k, [(10, 3), (8, 8), (12, 2)]))
    for qs in (IN_CLASS, AT_HOME):
        assert len(qs) == 18 and all(len(set(q["choices"])) == 4 for q in qs)


if __name__ == "__main__":
    check()
    cfg = dict(out=L.ROOT / "Module 3 topic 2", sub="REVIEW", page="m3t2-review", pdf="T2-Review", skills=SKILLS, ref=REF, per=3,
               hdr="MODULE 3 • TOPIC 2 • TEST REVIEW • {}", top="<b>TOPIC 2</b> Systems of Equations and Inequalities",
               name="Topic 2 Test Review", eyebrow="Module 3 · Topic 2 · Test Review")
    S.build(IN_CLASS, "in-class", "In Class", "Work with your group on paper first, then pick your answer. You see right away if it is correct and how to solve it.", **cfg)
    S.build(AT_HOME, "at-home", "At Home", "Homework: work each question on paper first, then pick your answer. You see right away if it is correct and how to solve it.", **cfg)
