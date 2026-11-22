"""Module 3 Topic 2 online work that feeds the gradebook (scores.html): a daily exit ticket for each of the 12 lesson days
(same items as the printed EXIT TICKET sheets; the written item gets answer choices online) and 2 homework sets per week
(weeks of Nov 30, Dec 7 and Jan 4; the other weeks use the at-home semester and Topic 2 reviews). Online only, no PDFs.
Each page comes in General, Section 504 (read aloud + reminders) and IEP (3 choices, formula, steps) versions.
Skill-based new items, not copies of the End of Topic 2 assessment.  Run from the Algebra 1 folder: python scripts/make_m3t2_online.py"""
from fractions import Fraction as F
import re

import make_m3t1_lessons as L
import make_m3t1_bell_1119 as B
import make_m3t2_daily as M
from make_m3t1_lessons import bq

OUT = L.ROOT / "Module 3 topic 2"

# Online choices for each day's written (open) exit item; first is correct. Optional new wording where the printed one asks to graph or explain.
OPEN = {
 (1, 1): ("Where does the line [[3x + 2y = 12]] cross each axis?", ["[[(4, 0)]] and [[(0, 6)]]", "[[(6, 0)]] and [[(0, 4)]]", "[[(3, 0)]] and [[(0, 2)]]", "[[(12, 0)]] and [[(0, 12)]]"]),
 (1, 2): ("Maya has $20 and saves $5 a week. Leo also has $20 and saves $5 a week. Which system models this, and how many solutions does it have?",
          ["[[y = 5x + 20]] and [[y = 5x + 20]]: infinitely many", "[[y = 5x + 20]] and [[y = 5x + 20]]: no solution",
           "[[y = 20x + 5]] and [[y = 20x + 5]]: infinitely many", "[[y = 5x + 20]] and [[y = 20x + 5]]: one solution"]),
 (2, 1): (None, ["[[(5, 9)]]", "[[(9, 5)]]", "[[(4, 8)]]", "[[(5, 4)]]"]),
 (2, 2): (None, ["floor $20, balcony $10", "floor $10, balcony $20", "floor $30, balcony $20", "floor $25, balcony $15"]),
 (3, 1): (None, ["[[(−3, 2)]]", "[[(2, −3)]]", "[[(3, 2)]]", "[[(−3, −2)]]"]),
 (3, 2): (None, ["[[(1, 2)]]", "[[(2, 1)]]", "[[(−1, 2)]]", "[[(1, −2)]]"]),
 (3, 3): (None, ["30 hot dogs and 20 drinks", "20 hot dogs and 30 drinks", "25 hot dogs and 25 drinks", "40 hot dogs and 10 drinks"]),
 (4, 1): ("How do you graph [[y > x − 2]]?", ["dashed line; shade above, the side with [[(0, 0)]]", "solid line; shade above, the side with [[(0, 0)]]",
          "dashed line; shade below, away from [[(0, 0)]]", "solid line; shade below, away from [[(0, 0)]]"]),
 (4, 2): ("A solid line passes through [[(0, 2)]] and [[(4, 0)]]. The half-plane below it is shaded. Which inequality is graphed?", ["[[y ≤ −½x + 2]]", "[[y ≥ −½x + 2]]", "[[y < −½x + 2]]", "[[y ≤ −2x + 2]]"]),
 (5, 1): ("Which point is a solution of [[y > x]] and [[y < 4]]?", ["[[(0, 2)]]", "[[(3, 1)]]", "[[(1, 5)]]", "[[(2, 2)]]"]),
 (5, 2): ("Which system of inequalities models the workout in Question 2?",
          ["[[w + r ≤ 40]] and [[5w + 10r ≥ 300]]", "[[w + r ≥ 40]] and [[5w + 10r ≤ 300]]", "[[w + r ≤ 40]] and [[10w + 5r ≥ 300]]", "[[w + r ≤ 300]] and [[5w + 10r ≥ 40]]"]),
 (5, 3): ("Why is [[(0, 1)]] not a solution of [[y > ⅔x + 1]] and [[y < −⅔x + 1]]?",
          ["It is on both dashed lines: [[1 > 1]] is false", "It makes both inequalities true", "It is in the shaded overlap", "It is below both lines"]),
}


def exit_items(n, d):
    out = []
    for it in M.EXIT[n, d]:
        q, ch = (it["q"], it["choices"]) if it["kind"] == "mc" else (OPEN[n, d][0] or it["q"], OPEN[n, d][1])
        out.append(bq(q, ch, it["work"], it["tip"], [s.strip() for s in re.split(r"→|;", it["work"]) if s.strip()]))
    return out


HW = [  # (slug, week, title, items)
 ("1", "Week of Nov 30", "Homework 1: Solving Systems by Graphing", [
  bq("What is the [[x]]-intercept of [[4x + 3y = 24]]?", ["[[(6, 0)]]", "[[(0, 8)]]", "[[(8, 0)]]", "[[(4, 0)]]"], "Set [[y = 0]]: [[4x = 24]], [[x = 6]].",
     "x-intercept: set [[y = 0]]", ["Set [[y = 0]]: [[4x = 24]].", "Divide by 4: [[x = 6]].", "Point: [[(6, 0)]]."]),
  bq("What is the [[y]]-intercept of [[5x − 2y = 10]]?", ["[[(0, −5)]]", "[[(0, 5)]]", "[[(2, 0)]]", "[[(0, −2)]]"], "Set [[x = 0]]: [[−2y = 10]], [[y = −5]].",
     "y-intercept: set [[x = 0]]", ["Set [[x = 0]]: [[−2y = 10]].", "Divide by −2: [[y = −5]].", "Point: [[(0, −5)]]."]),
  bq("Which point is the solution of [[y = x + 1]] and [[y = −2x + 7]]?", ["[[(2, 3)]]", "[[(3, 2)]]", "[[(1, 2)]]", "[[(0, 1)]]"],
     "[[3 = 2 + 1]] and [[3 = −4 + 7]]: both true.", "the solution makes BOTH equations true", ["Try [[(2, 3)]] in [[y = x + 1]]: [[3 = 3]].", "In [[y = −2x + 7]]: [[3 = 3]].", "Both true."]),
  bq("Is [[(4, 1)]] a solution of [[x + y = 5]] and [[x − y = 3]]?", ["Yes, it makes both equations true", "No, it only works in [[x + y = 5]]",
     "No, it only works in [[x − y = 3]]", "No, it works in neither"], "[[4 + 1 = 5]] and [[4 − 1 = 3]].", "check the point in both equations",
     ["[[4 + 1 = 5]] ✓.", "[[4 − 1 = 3]] ✓.", "Both true: yes."]),
  bq("Pens cost $2 and notebooks cost $3. Ana bought 10 items for $24. Which system models this?", ["[[p + n = 10]] and [[2p + 3n = 24]]",
     "[[p + n = 24]] and [[2p + 3n = 10]]", "[[2p + n = 10]] and [[p + 3n = 24]]", "[[p + n = 10]] and [[3p + 2n = 24]]"],
     "Items: [[p + n = 10]]. Money: [[2p + 3n = 24]].", "one equation for the count, one for the money", ["Count: [[p + n = 10]].", "Money: $2 each pen, $3 each notebook: [[2p + 3n = 24]]."]),
  bq("How many solutions does [[y = −3x + 2]] and [[y = −3x + 5]] have?", ["No solution", "One solution", "Infinitely many", "Two solutions"],
     "Same slope, different [[y]]-intercepts: parallel lines never cross.", "same slope, different [[b]]: no solution", ["Slopes: −3 and −3.", "[[y]]-intercepts: 2 and 5.", "Parallel: no solution."]),
  bq("Where do the lines [[y = 2x + 6]] and [[y = −x + 3]] cross?", ["[[(−1, 4)]]", "[[(1, 4)]]", "[[(4, −1)]]", "[[(−1, 2)]]"],
     "[[2(−1) + 6 = 4]] and [[1 + 3 = 4]].", "the crossing point works in both", ["Set equal: [[2x + 6 = −x + 3]].", "[[3x = −3]], [[x = −1]].", "[[y = 2(−1) + 6 = 4]]."]),
  bq("Gym A costs $20 to join plus $5 a visit. Gym B costs $10 a visit. When do they cost the same?", ["4 visits, $40", "2 visits, $20", "4 visits, $20", "5 visits, $50"],
     "[[5x + 20 = 10x]] → [[x = 4]], cost [[10(4) = 40]].", "set the two costs equal", ["A: [[y = 5x + 20]]. B: [[y = 10x]].", "[[5x + 20 = 10x]] → [[x = 4]].", "Cost: [[10(4) = 40]]."])]),
 ("2", "Week of Nov 30", "Homework 2: Solving Systems by Substitution", [
  bq("Solve: [[y = 2x]] and [[x + y = 18]].", ["[[(6, 12)]]", "[[(12, 6)]]", "[[(9, 18)]]", "[[(6, 18)]]"], "[[x + 2x = 18]] → [[x = 6]], [[y = 12]].",
     "replace [[y]] with [[2x]]", ["[[x + 2x = 18]].", "[[3x = 18]], [[x = 6]].", "[[y = 2(6) = 12]]."]),
  bq("Which equation do you get by substituting [[x = 3y − 1]] into [[2x + y = 12]]?", ["[[2(3y − 1) + y = 12]]", "[[2x + 3y − 1 = 12]]", "[[6y − 1 + y = 12]]", "[[2(3y) + y = 12]]"],
     "Replace [[x]] with the whole expression [[3y − 1]], in parentheses.", "put the whole expression in parentheses", ["[[x]] becomes [[(3y − 1)]].", "[[2(3y − 1) + y = 12]]."]),
  bq("Solve: [[y = x − 3]] and [[2x + y = 9]].", ["[[(4, 1)]]", "[[(1, 4)]]", "[[(3, 0)]]", "[[(4, −1)]]"], "[[2x + x − 3 = 9]] → [[x = 4]], [[y = 1]].",
     "replace [[y]] with [[x − 3]]", ["[[2x + (x − 3) = 9]].", "[[3x = 12]], [[x = 4]].", "[[y = 4 − 3 = 1]]."]),
  bq("Solve: [[x + y = 7]] and [[y = x + 7]].", ["[[(0, 7)]]", "[[(7, 0)]]", "[[(7, 14)]]", "[[(1, 6)]]"], "[[x + x + 7 = 7]] → [[x = 0]], [[y = 7]].",
     "replace [[y]] with [[x + 7]]", ["[[x + (x + 7) = 7]].", "[[2x = 0]], [[x = 0]].", "[[y = 0 + 7 = 7]]."]),
  bq("Solve: [[y = 4x + 1]] and [[8x − 2y = 5]].", ["No solution", "Infinitely many solutions", "[[(0, 1)]]", "[[(1, 5)]]"],
     "[[8x − 2(4x + 1) = 5]] → [[−2 = 5]], false.", "false statement: no solution", ["[[8x − 8x − 2 = 5]].", "[[−2 = 5]] is false.", "No solution."]),
  bq("Solve: [[y = −x + 3]] and [[3x + 3y = 9]].", ["Infinitely many solutions", "No solution", "[[(0, 3)]] only", "[[(3, 0)]] only"],
     "[[3x + 3(−x + 3) = 9]] → [[9 = 9]], always true.", "true statement: infinitely many", ["[[3x − 3x + 9 = 9]].", "[[9 = 9]] is always true.", "Same line: infinitely many."]),
  bq("An adult ticket costs $4 more than a student ticket. 2 adult and 3 student tickets cost $38. What does a student ticket cost?", ["$6", "$10", "$7.60", "$8"],
     "[[2(s + 4) + 3s = 38]] → [[5s = 30]] → [[s = 6]].", "[[a = s + 4]], then substitute", ["[[a = s + 4]].", "[[2(s + 4) + 3s = 38]] → [[5s + 8 = 38]].", "[[s = 6]]."]),
  bq("Two numbers add to 30. One is 4 times the other. What are the numbers?", ["6 and 24", "5 and 25", "4 and 26", "10 and 20"],
     "[[x + 4x = 30]] → [[x = 6]], other [[24]].", "[[y = 4x]] and [[x + y = 30]]", ["[[x + 4x = 30]].", "[[5x = 30]], [[x = 6]].", "[[4(6) = 24]]."])]),
 ("3", "Week of Dec 7", "Homework 1: Solving Systems with Linear Combinations", [
  bq("Solve: [[x + y = 10]] and [[x − y = 4]].", ["[[(7, 3)]]", "[[(3, 7)]]", "[[(7, −3)]]", "[[(6, 4)]]"], "Add: [[2x = 14]], [[x = 7]], [[y = 3]].",
     "add the equations: [[y]] and [[−y]] drop out", ["Add: [[2x = 14]].", "[[x = 7]].", "[[7 + y = 10]], [[y = 3]]."]),
  bq("Solve: [[3x + 2y = 16]] and [[−3x + y = −10]].", ["[[(4, 2)]]", "[[(2, 4)]]", "[[(4, −2)]]", "[[(6, −1)]]"], "Add: [[3y = 6]], [[y = 2]], [[3x + 4 = 16]], [[x = 4]].",
     "[[3x]] and [[−3x]] are opposites: add", ["Add: [[3y = 6]], [[y = 2]].", "[[3x + 2(2) = 16]].", "[[3x = 12]], [[x = 4]]."]),
  bq("To make the [[y]]-terms opposites in [[2x + 3y = 7]] and [[5x − y = 9]], multiply the second equation by…", ["3", "−3", "2", "5"],
     "[[3(−y) = −3y]], the opposite of [[3y]].", "make the coefficients opposites", ["[[y]]-coefficients: 3 and −1.", "[[−1 × 3 = −3]], opposite of 3.", "Multiply by 3."]),
  bq("Solve: [[2x + 3y = 7]] and [[5x − y = 9]].", ["[[(2, 1)]]", "[[(1, 2)]]", "[[(2, −1)]]", "[[(−2, 1)]]"],
     "× 3: [[15x − 3y = 27]]; add: [[17x = 34]], [[x = 2]], [[y = 1]].", "multiply the second equation by 3, then add", ["[[15x − 3y = 27]].", "Add: [[17x = 34]], [[x = 2]].", "[[5(2) − y = 9]], [[y = 1]]."]),
  bq("Multiply every term of [[2x − 5y = 3]] by 4. What do you get?", ["[[8x − 20y = 12]]", "[[8x − 5y = 3]]", "[[8x − 20y = 3]]", "[[6x − y = 7]]"],
     "Every term, including the right side: [[8x − 20y = 12]].", "multiply EVERY term, both sides", ["[[4 · 2x = 8x]].", "[[4 · (−5y) = −20y]].", "[[4 · 3 = 12]]."]),
  bq("Solve: [[2x + 3y = 12]] and [[3x + 2y = 13]].", ["[[(3, 2)]]", "[[(2, 3)]]", "[[(6, 0)]]", "[[(1, 5)]]"],
     "× 3 and × (−2): [[6x + 9y = 36]], [[−6x − 4y = −26]]; add: [[5y = 10]], [[y = 2]], [[x = 3]].", "multiply both equations to make opposites",
     ["[[6x + 9y = 36]] and [[−6x − 4y = −26]].", "Add: [[5y = 10]], [[y = 2]].", "[[2x + 6 = 12]], [[x = 3]]."]),
  bq("You add two equations and get [[0 = 6]]. What does that mean?", ["No solution", "Infinitely many solutions", "[[x = 0]]", "The solution is [[(0, 6)]]"],
     "A false statement means the lines are parallel: no solution.", "false statement: no solution", ["Both variables dropped out.", "[[0 = 6]] is false.", "No solution."]),
  bq("Solve: [[½x + y = 5]] and [[x − y = 4]].", ["[[(6, 2)]]", "[[(2, 6)]]", "[[(4, 0)]]", "[[(8, 4)]]"], "Add: [[1½x = 9]], [[x = 6]], [[y = 2]].",
     "[[y]] and [[−y]] are opposites: add", ["Add: [[1½x = 9]].", "[[x = 6]].", "[[6 − y = 4]], [[y = 2]]."])]),
 ("4", "Week of Dec 7", "Homework 2: Systems in Real-World Problems", [
  bq("A snack stand sold 40 bags: chips for $1 and cookies for $2. It made $65. How many bags of cookies did it sell?", ["25", "15", "20", "32.5"],
     "[[c + k = 40]], [[c + 2k = 65]]: subtract, [[k = 25]].", "one equation for bags, one for money", ["[[c + k = 40]], [[c + 2k = 65]].", "Subtract: [[k = 25]].", "[[c = 15]]."]),
  bq("Which method is fastest for [[y = 3x − 2]] and [[4x + 2y = 16]]?", ["Substitution, because [[y]] is already alone", "Linear combinations, because the [[x]]-terms are opposites",
     "Graphing, because both are in standard form", "None: the system has no solution"], "[[y]] is already alone in the first equation.", "variable alone? use substitution",
     ["Look for a variable already alone.", "[[y = 3x − 2]]: substitute it."]),
  bq("Solve: [[y = 3x − 2]] and [[4x + 2y = 16]].", ["[[(2, 4)]]", "[[(4, 2)]]", "[[(2, −4)]]", "[[(3, 7)]]"], "[[4x + 2(3x − 2) = 16]] → [[10x = 20]], [[x = 2]], [[y = 4]].",
     "replace [[y]] with [[3x − 2]]", ["[[4x + 6x − 4 = 16]].", "[[10x = 20]], [[x = 2]].", "[[y = 3(2) − 2 = 4]]."]),
  bq("A jar has 20 dimes and quarters worth $3.20. How many quarters are there?", ["8", "12", "10", "16"],
     "[[d + q = 20]], [[10d + 25q = 320]] → [[15q = 120]], [[q = 8]].", "count equation and value equation (in cents)", ["[[d = 20 − q]].", "[[10(20 − q) + 25q = 320]].", "[[15q = 120]], [[q = 8]]."]),
  bq("Plan A costs $30 plus $0.10 a minute. Plan B costs $20 plus $0.15 a minute. After how many minutes do they cost the same?", ["200 minutes", "100 minutes", "50 minutes", "2,000 minutes"],
     "[[30 + 0.1m = 20 + 0.15m]] → [[10 = 0.05m]] → [[m = 200]].", "set the two costs equal", ["[[30 + 0.1m = 20 + 0.15m]].", "[[10 = 0.05m]].", "[[m = 200]]."]),
  bq("Making shirts costs $500 plus $3 per shirt. Each shirt sells for $8. How many shirts must be sold to break even?", ["100 shirts", "63 shirts", "167 shirts", "45 shirts"],
     "[[8x = 500 + 3x]] → [[5x = 500]] → [[x = 100]].", "break even: income = cost", ["Income [[8x]], cost [[500 + 3x]].", "[[8x = 500 + 3x]].", "[[5x = 500]], [[x = 100]]."]),
  bq("Solve: [[6x + 5y = 7]] and [[4x − 3y = 11]].", ["[[(2, −1)]]", "[[(−1, 2)]]", "[[(2, 1)]]", "[[(−2, 1)]]"],
     "× 2 and × (−3): [[12x + 10y = 14]], [[−12x + 9y = −33]]; add: [[19y = −19]], [[y = −1]], [[x = 2]].", "multiply both equations to make opposites",
     ["[[12x + 10y = 14]], [[−12x + 9y = −33]].", "Add: [[19y = −19]], [[y = −1]].", "[[6x − 5 = 7]], [[x = 2]]."]),
  bq("A 10-pound trail mix uses nuts at $6 a pound and raisins at $2 a pound. It costs $44. How many pounds of nuts are in it?", ["6", "4", "5", "7.3"],
     "[[n + r = 10]], [[6n + 2r = 44]] → [[4n = 24]], [[n = 6]].", "pounds equation and cost equation", ["[[r = 10 − n]].", "[[6n + 2(10 − n) = 44]].", "[[4n = 24]], [[n = 6]]."])]),
 ("5", "Week of Jan 4", "Homework 1: Graphing Linear Inequalities", [
  bq("What kind of boundary line does [[y ≥ 2x − 1]] have?", ["solid, because of ≥", "dashed, because of ≥", "solid, because the slope is 2", "dashed, because the [[y]]-intercept is −1"],
     "≥ and ≤ include the line: solid.", "≤ or ≥: solid · &lt; or &gt;: dashed", ["The symbol is ≥.", "≥ includes the line.", "Solid."]),
  bq("Is [[(1, 3)]] a solution of [[y > 2x + 1]]?", ["No, because [[3 > 3]] is false", "Yes, because [[3 = 3]]", "Yes, because [[3 > 1]]", "No, because [[3 < 1]]"],
     "[[2(1) + 1 = 3]], and [[3 > 3]] is false.", "substitute and check the inequality", ["[[2(1) + 1 = 3]].", "Is [[3 > 3]]? No.", "Not a solution."]),
  bq("Which point is a solution of [[y < −x + 4]]?", ["[[(0, 0)]]", "[[(3, 2)]]", "[[(4, 1)]]", "[[(2, 5)]]"], "[[0 < 0 + 4]]: true.",
     "substitute each point", ["[[(0, 0)]]: [[0 < 4]] ✓.", "[[(3, 2)]]: [[2 < 1]] ✗.", "[[(0, 0)]] works."]),
  bq("You graph [[2x + y ≤ 6]]. Which side do you shade?", ["the side with [[(0, 0)]] (below the line)", "the side without [[(0, 0)]] (above the line)", "only the line", "nothing: no solutions"],
     "Test [[(0, 0)]]: [[0 ≤ 6]] is true, so shade its side.", "test [[(0, 0)]]: true → shade its side", ["Test [[(0, 0)]]: [[2(0) + 0 ≤ 6]].", "[[0 ≤ 6]] is true.", "Shade the side with [[(0, 0)]]."]),
  bq("A team needs at least 15 points from 2-point shots [[x]] and 3-point shots [[y]]. Which inequality models this?", ["[[2x + 3y ≥ 15]]", "[[2x + 3y ≤ 15]]", "[[2x + 3y > 15]]", "[[3x + 2y ≥ 15]]"],
     "at least → ≥; 2 points each [[x]], 3 each [[y]].", "at least ≥ · at most ≤", ["Points: [[2x + 3y]].", "At least 15: [[≥ 15]]."]),
  bq("A dashed line goes through [[(0, −1)]] and [[(2, 3)]]. The side above it is shaded. Which inequality is graphed?", ["[[y > 2x − 1]]", "[[y ≥ 2x − 1]]", "[[y < 2x − 1]]", "[[y > ½x − 1]]"],
     "Slope [[4/2 = 2]], [[y]]-intercept −1; dashed and above → &gt;.", "dashed: &lt; or &gt; · above: &gt;", ["Slope: [[(3 − (−1)) ÷ 2 = 2]].", "[[b = −1]].", "Dashed, above: [[y > 2x − 1]]."]),
  bq("Solve [[3x − y < 6]] for [[y]].", ["[[y > 3x − 6]]", "[[y < 3x − 6]]", "[[y > −3x + 6]]", "[[y < −3x − 6]]"],
     "[[−y < −3x + 6]]; divide by −1 and flip: [[y > 3x − 6]].", "dividing by a negative flips the sign", ["Subtract [[3x]]: [[−y < −3x + 6]].", "Divide by −1, flip: [[y > 3x − 6]]."]),
  bq("Movies cost $8 and snacks cost $4. Jo can spend at most $40: [[8m + 4s ≤ 40]]. Can Jo buy 3 movies and 4 snacks?", ["Yes, because [[40 ≤ 40]]", "No, because [[40 < 40]] is false",
     "No, because [[44 > 40]]", "Yes, because [[28 ≤ 40]]"], "[[8(3) + 4(4) = 40]], and [[40 ≤ 40]] is true.", "substitute, then check ≤",
     ["[[8(3) = 24]], [[4(4) = 16]].", "[[24 + 16 = 40]].", "[[40 ≤ 40]] ✓."])]),
 ("6", "Week of Jan 4", "Homework 2: Systems of Linear Inequalities", [
  bq("Which point is a solution of [[y > x]] and [[y ≤ 3]]?", ["[[(1, 2)]]", "[[(2, 1)]]", "[[(1, 4)]]", "[[(3, 3)]]"], "[[2 > 1]] and [[2 ≤ 3]]: both true.",
     "a solution makes EVERY inequality true", ["[[(1, 2)]]: [[2 > 1]] ✓.", "[[2 ≤ 3]] ✓.", "Both true."]),
  bq("What is the solution set of a system of inequalities?", ["where the shaded regions overlap", "everywhere either region is shaded", "only the point where the lines cross", "the unshaded region"],
     "A solution must make every inequality true: the overlap.", "the overlap is the solution set", ["Shade each inequality.", "Keep only the overlap."]),
  bq("Is [[(2, 2)]] a solution of [[y ≥ x]] and [[y < −x + 3]]?", ["No, it fails [[y < −x + 3]]", "Yes, it works in both", "No, it fails [[y ≥ x]]", "No, it fails both"],
     "[[2 ≥ 2]] ✓ but [[2 < 1]] ✗.", "check every inequality", ["[[2 ≥ 2]] ✓.", "[[2 < −2 + 3 = 1]] ✗.", "Not a solution."]),
  bq("Sam babysits for $10 an hour ([[b]]) and tutors for $15 an hour ([[t]]). Sam works at most 20 hours and wants to earn at least $200. Which system models this?",
     ["[[b + t ≤ 20]] and [[10b + 15t ≥ 200]]", "[[b + t ≥ 20]] and [[10b + 15t ≤ 200]]", "[[b + t ≤ 20]] and [[15b + 10t ≥ 200]]", "[[b + t ≤ 200]] and [[10b + 15t ≥ 20]]"],
     "hours at most 20: ≤; money at least 200: ≥.", "at most ≤ · at least ≥", ["Hours: [[b + t ≤ 20]].", "Money: [[10b + 15t ≥ 200]]."]),
  bq("In Sam's system, is 10 hours babysitting and 8 hours tutoring a solution?", ["Yes: [[18 ≤ 20]] and [[220 ≥ 200]]", "No: [[18 > 20]]", "No: [[220 < 200]]", "No: it is on a boundary line"],
     "[[10 + 8 = 18 ≤ 20]]; [[100 + 120 = 220 ≥ 200]].", "check both inequalities", ["Hours: [[18 ≤ 20]] ✓.", "Money: [[10(10) + 15(8) = 220 ≥ 200]] ✓.", "Yes."]),
  bq("Why does the graph of Sam's system stay in the first quadrant?", ["Sam can't work a negative number of hours", "The lines only cross there", "Inequalities are always positive", "The boundary lines are dashed"],
     "Hours can't be negative, so [[b ≥ 0]] and [[t ≥ 0]].", "in a story: no negative amounts", ["Hours are 0 or more.", "So stay where [[b ≥ 0]], [[t ≥ 0]]."]),
  bq("Which point is in the overlap of [[y < 2x]] and [[y > −x + 3]]?", ["[[(2, 2)]]", "[[(0, 4)]]", "[[(1, 1)]]", "[[(3, 7)]]"], "[[2 < 4]] and [[2 > 1]]: both true.",
     "check the point in both", ["[[(2, 2)]]: [[2 < 4]] ✓.", "[[2 > −2 + 3 = 1]] ✓.", "Both true."]),
  bq("A point sits exactly on a dashed boundary line. Is it a solution of that inequality?", ["No, dashed lines are not included", "Yes, every point on a line is a solution",
     "Only if it also is on a solid line", "Yes, it is the only solution"], "Dashed means &lt; or &gt;: the line itself is not included.", "dashed: the line is NOT included",
     ["Dashed: &lt; or &gt;.", "Equal is not allowed.", "Not a solution."])]),
]


def check():
    sol = lambda eqs, x, y: all(a * x + b * y == c for a, b, c in eqs)
    for (n, d), (_, ch) in OPEN.items():
        assert len(set(ch)) == 4 and M.EXIT[n, d][2]["kind"] == "open", (n, d)
    assert 3 * 4 == 12 and 2 * 6 == 12 and 3 * 6 != 12
    assert sol([(-1, 1, 4), (3, 1, 24)], 5, 9) and not sol([(-1, 1, 4), (3, 1, 24)], 9, 5) and not sol([(-1, 1, 4), (3, 1, 24)], 4, 8)
    assert 300 * 20 + 200 * 10 == 8000 and 300 * 30 + 200 * 20 != 8000 and 300 * 25 + 200 * 15 != 8000
    assert sol([(2, 5, 4), (-2, 3, 12)], -3, 2) and not any(sol([(2, 5, 4), (-2, 3, 12)], *p) for p in [(2, -3), (3, 2), (-3, -2)])
    assert sol([(4, 3, 10), (3, 2, 7)], 1, 2) and not any(sol([(4, 3, 10), (3, 2, 7)], *p) for p in [(2, 1), (-1, 2), (1, -2)])
    assert sol([(1, 1, 50), (3, 2, 130)], 30, 20) and not any(sol([(1, 1, 50), (3, 2, 130)], *p) for p in [(20, 30), (25, 25), (40, 10)])
    assert [y > x and y < 4 for x, y in [(0, 2), (3, 1), (1, 5), (2, 2)]] == [True, False, False, False]
    # homework
    assert 4 * 6 == 24 and -2 * -5 == 10
    assert sol([(-1, 1, 1), (2, 1, 7)], 2, 3) and not any(sol([(-1, 1, 1), (2, 1, 7)], *p) for p in [(3, 2), (1, 2), (0, 1)])
    assert 2 * -1 + 6 == 4 == 1 + 3 and 5 * 4 + 20 == 10 * 4 and 5 * 5 + 20 != 50
    assert sol([(-2, 1, 0), (1, 1, 18)], 6, 12) and sol([(-1, 1, -3), (2, 1, 9)], 4, 1) and not sol([(-1, 1, -3), (2, 1, 9)], 3, 0)
    assert sol([(1, 1, 7), (-1, 1, 7)], 0, 7) and not sol([(1, 1, 7), (-1, 1, 7)], 1, 6)
    assert all(8 * x - 2 * (4 * x + 1) == -2 for x in range(-3, 4)) and all(3 * x + 3 * (-x + 3) == 9 for x in range(-3, 4))
    assert 2 * (6 + 4) + 3 * 6 == 38 and 6 + 24 == 30 and 24 == 4 * 6
    assert sol([(1, 1, 10), (1, -1, 4)], 7, 3) and sol([(3, 2, 16), (-3, 1, -10)], 4, 2) and not sol([(3, 2, 16), (-3, 1, -10)], 6, -1)
    assert sol([(2, 3, 7), (5, -1, 9)], 2, 1) and not any(sol([(2, 3, 7), (5, -1, 9)], *p) for p in [(1, 2), (2, -1), (-2, 1)])
    assert sol([(2, 3, 12), (3, 2, 13)], 3, 2) and not any(sol([(2, 3, 12), (3, 2, 13)], *p) for p in [(2, 3), (6, 0), (1, 5)])
    assert sol([(F(1, 2), 1, 5), (1, -1, 4)], 6, 2) and not any(sol([(F(1, 2), 1, 5), (1, -1, 4)], *p) for p in [(2, 6), (4, 0), (8, 4)])
    assert sol([(1, 1, 40), (1, 2, 65)], 15, 25) and sol([(1, 1, 20), (10, 25, 320)], 12, 8) and not sol([(1, 1, 20), (10, 25, 320)], 10, 10)
    assert sol([(-3, 1, -2), (4, 2, 16)], 2, 4) and not sol([(-3, 1, -2), (4, 2, 16)], 3, 7)
    assert 30 + F(1, 10) * 200 == 20 + F(15, 100) * 200 and 8 * 100 == 500 + 3 * 100
    assert sol([(6, 5, 7), (4, -3, 11)], 2, -1) and not any(sol([(6, 5, 7), (4, -3, 11)], *p) for p in [(-1, 2), (2, 1), (-2, 1)])
    assert sol([(1, 1, 10), (6, 2, 44)], 6, 4)
    assert not 3 > 2 * 1 + 1 and [y < -x + 4 for x, y in [(0, 0), (3, 2), (4, 1), (2, 5)]] == [True, False, False, False]
    assert all((3 * x - y < 6) == (y > 3 * x - 6) for x in range(-3, 4) for y in range(-12, 12)) and 8 * 3 + 4 * 4 == 40
    assert [y > x and y <= 3 for x, y in [(1, 2), (2, 1), (1, 4), (3, 3)]] == [True, False, False, False]
    assert 2 >= 2 and not 2 < -2 + 3 and 10 + 8 <= 20 and 10 * 10 + 15 * 8 == 220
    assert [y < 2 * x and y > -x + 3 for x, y in [(2, 2), (0, 4), (1, 1), (3, 7)]] == [True, False, False, False]
    for _, _, _, qs in HW:
        assert len(qs) == 8 and all(len(set(q["choices"])) == 4 for q in qs)


def build():
    L.OUT = OUT
    for (n, d), date in M.DATES.items():
        tag = f"m3t2-{n}"
        L.ACC[tag] = {"ref": M.REF[n]}
        lab = f"{date[:3]} {int(date[4:6])}/{int(date[7:9])}"
        B.exit_pages(tag, exit_items(n, d), f"m3t2-lesson{n}-exit-day{d}.html", f"Topic 2 Lesson {n} Exit Ticket · {lab}",
                     f"Module 3 · Topic 2 · Lesson {n} · Day {d} · Exit Ticket", "Exit Ticket: Show What You Know",
                     "Work each question on paper first. Answer all 3, then submit. Your score goes to your teacher.")
    for slug, week, title, qs in HW:
        tag = f"m3t2-hw{slug}"
        L.ACC[tag] = {"ref": M.REF[{"1": 1, "2": 2, "3": 3, "4": 3, "5": 4, "6": 5}[slug]]}
        B.exit_pages(tag, qs, f"m3t2-homework-{slug}.html", f"Topic 2 {week} · {title}", f"Module 3 · Topic 2 · {week} · Homework",
                     title.split(": ", 1)[1], "Homework: work each question on paper first, then pick your answer. You see right away if it is correct and how to solve it. "
                     "Your score goes to your teacher when you finish all 8.", "homework")


if __name__ == "__main__":
    check()
    build()
