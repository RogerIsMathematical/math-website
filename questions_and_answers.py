# Create a Question class to represent each question and its properties
class Question:
    # Init method to initialize question properties
    def __init__(self, id, prompt, answer, topic=None, difficulty=None, explanation=None):
        self.id = id
        self.prompt = prompt
        self.answer = answer
        self.topic = topic
        self.difficulty = difficulty
        self.explanation = explanation

    # Method to check if the user's answer is correct
    def check_answer(self, user_answer):
        return str(user_answer).strip() == str(self.answer).strip()

    # Method to convert question properties to a dictionary for easy access and rendering
    def to_dict(self):
        return {
            "id": self.id,
            "prompt": self.prompt,
            "topic": self.topic,
            "difficulty": self.difficulty
        }

#Question prompts, answers, solutions, and topics/difficulties are stored in separate dictionaries for easy access and organization. The return_questions function allows for filtering questions based on topic and difficulty.
question_prompts = {
    1: "If  $a+b = 10$, $b+c = 15$, and $a+c = 21$, what is the value of $a$?",
    2: "If the derivative of $f(x) = x^3 + 2x^2 + 3x + 4$ is $f'(x)$, what is $f'(2)$?",
    3: "How many ways are there to arrange the letters in the word $ROGER$?",
    4: "What is the value of $3*3 + 2*3*7 + 49$?",
    5: "Given a quadrilateral with side lengths $30, 40, 48$, and $14$ in that order, what is the area of its circumcircle divided by $\pi$?",
    6: "Walter Black and Jessie Purplewoman cooked $200$ pounds of math per week for $3$ months ($4$ weeks), if Gustavo Fling pays Walter and Jessie $55$ dollars per pound how much money does Walter and Jessie make each (assuming they split $50$/$50$)?",
    7: "Rudolph Kickdeer (leader of the fourth wrench) hated the Glues. So to get rid of them, he executed $6x+7$ Glues per day (where $x$ is the amount of days). Unfortunately for Rudolph, he was fired after three years of executing Glues. How many Glues did he execute over the three years (assuming there aren't any leap years) ?",
    8: "Jerry Einstein (owner of Einstein Island) really liked little squirrels. He liked them so much, he started to make his own at a rate of $2^x$ squirrels per week (where $x$ is the number of weeks). Unluckily for him, he got caught by the squirrel police after 6 weeks of making squirrels. How many squirrels did he make in total?",
    9: "Find the exponent of the highest power of $3$ that divides $16^{1458}-11^{1458}$.",
    10: "Given triangle ABC with $AB = 3, BC = 4$, and $AC = 5$, let $X$ be the intersection of the angle bisectors of triangle $ABC$. If the sum of the distances from $X$ to $A, B$, and $C$ can be written in the form $\sqrt{a}+\sqrt{b}+\sqrt{c}$, find $a+b+c$.",
    11: "Find the number of ways to arrange the letters in the word $MATHLOVERS$ such that that $M$, $L$, and $S$ are non-adjacent to each other.",
    12: "What is the value of $1+2+3+...+100$?",
    13: "Let S be the set of all positive integers $n < 100$ such that $n$ is relatively prime to $100$. Find the remainder when the sum of the $40$th power of each number in S is divided by $100$.",
    14: "Find the sum of the squares of the roots of $x^{99}+2x^{98}+1$.",
    15: "Roger and Carter are playing table tennis. The probability that Roger wins a game is $6/7$. The probability that the score will be $2$ to $1$ with Roger having $2$ points at some point is $m$/$n$ where m and n are relatively prime integers. Find $m+n$",
    16: "If $x + 2/x = 5$, what is the value of $x^2+4/x^2$? ",
    17: "Jack was walking to school at a speed of $4$ miles per hour, but had to stay after class to do homework so he ran back home at a speed of $12$ miles per hour. What was Jack’s average speed over the two trips in miles per hour?",
    18: "Find $225^2-224^2$.",
    19: "How many ways are there to put $8$ identical oranges into $4$ distinguishable boxes?",
    20: "If the ratio of the area of a hexagon to the area of a square with the same side length can be written in the form $a\sqrt(b)/c$ where $b$ is squarefree and $a$ and $c$ are coprime, find the value of $a+b+c$.",
    21: "Find the remainder when $84^{12}$ is divided by $15$.",
    22: "If the sum of the numerical values of the circumference and area of a circle with radius 5 can be written in the form $n\pi$, what is the value of $n$?",
    23: "Let the origin be point $O$, and let $R$ denote the circle centered at ($3$, $4$) with radius $1$. Let $X$ be the point ($3$, $0$), and let $Z$ denote the point of tangency to $R$ of a line through $O$, closer to $X$. If the value of $ZX$ can be written in the form $(\sqrt{a}-b)/c$, find the value of $a+b+c$.",
    24: "Find the number of intersection points of any two of the graphs of $xy=1$, $xy= -1$, and $y= -x^2+x+5$ in the coordinate plane.",
    25: "Given a circle of radius $52$ with two chords of length $96$ intersecting at a point $50$ units away from the center of the circle, the shortest distance between two points that are both endpoints of the two distinct chords can be represented as $m/n$. Find the value of $m+n$.",
    26: "Nilan the Villain is trying to crack open a safe that holds the key to donut city. His only clue is that the nonzero digits of the $4$ digit code sum to an integer less than $13$. How many possible combinations are there?",
    27: "Alice, Carter, and Muhammad are on a doomed expedition to the planet of Allenia and they have $8$ rations left between them after eating a meal yesterday. Alice requires 2 rations a day while Carter and Muhammad need $1$ ration. Each can only tolerate $3$ days of consecutive starving. $4$ days will kill them. To measure their success, each day, the trio will get points for how many of them are still living, $1$ point for each person. What is the maximum number of points that they can obtain before they all die of starvation?",
}


answers = {
    1: 8,
    2: 23,
    3: 120,
    4: 100,
    5: 625,
    6: 66000,
    7: 3608025,
    8: 126,
    9: 9,
    10: 17,
    11: 1693440,
    12: 5050,
    13: 40,
    14: 4,
    15: 451,
    16: 21,
    17: 6,
    18: 449,
    19: 165,
    20: 8,
    21: 6,
    22: 35,
    23: 392,
    24: 6,
    25: 149,
    26: 495,
    27: 41,
}

solutions = {
    1: "Add the three equations together to get 2a + 2b + 2c = 46. Divide by 2 to get a + b + c = 23. Subtract the first equation from this to get c = 13. Subtract the second equation from this to get a = 8.",
    2: "The derivative of f(x) is f'(x) = 3x^2 + 4x + 3. Plug in x = 2 to get f'(2) = 3(2)^2 + 4(2) + 3 = 23.",
    3: "The word ROGER has 5 different letters so there are 5! = 120 ways to arrange the letters.",
    4: "Notice that 49 = 7*7, so we can rewrite the expression as 3*3 + 2*3*7 + 7*7. This is a perfect square trinomial, so we can factor it as (3+7)^2 = 100.",
    5: "Notice how there is a 30-40-50 right triangle and a 14-48-50 right triangle. This means that the diameter is 50, so the radius is 25. The area of the circumcircle is pi*25^2 = 625pi, so the answer is 625.",
    6: "200 * 3 * 4 = 2400. 2400 * 55 = 132000. 132000 / 2 = 66000.",
    7: "365*3*7=7665. 6(1+2+3+...+365*3) = 6(1+2+...+10995) = 6(10995*10996/2) = 3600360. Add these together to get 3608025.",
    8: "2+2^2+2^3+...+2^6 = 2^7-2 = 126.",
    9: "Note that 16-11 = 5 which is not divisible by 3, so we can't use LTE just yet. We can rewrite the expression as 256^729 - 121^729, and since 256 - 121 = 135 which is 27*5, we can now use LTE ==> ans = v_2(135) + v_2(729) = 3 + 6 = 9.",
    10: "The intersection of the angle bisectors is the incenter. So the radius is (3+4-5)/2 = 1. The distance between X and b is sqrt(1^2+1^2)=sqrt(2). The distance between X and C is sqrt(3^2+1^2)=sqrt(10). The distance between X and A is sqrt(2^2+1^2) = sqrt(5). Thus, the answer is 2+10+5 = 17",
    11: "There are 7! ways to arrange the letters that are not M, L, and S. There 3! ways to arrange the letters M, L, and S. To find the number of ways to place them in the 10 slots, we can use 8 slots instead of 10 and add an extra slot between each letter so they are guaranteed to be non adjacent. Thus, the answer is 7! * 6 * nCr(8,3) = 1693440.",
    12: "The formula for the sum of the first n positive integers is n(n+1)/2. Plug in n = 100 to get 100*101/2 = 5050.",
    13: "Since the totient of $100$ is $40$, we can use Euler's theorem to say that $a^{40}$ is congruent to $1$ mod $100$ for all $a$ in S. Thus, the sum of the $40$th power of each number in S is congruent to the number of elements in S mod $100$. The number of elements in S is $\phi(100) = 40$, so the answer is $\boxed{40}$.",
    14: "By newton sums, we have $1s_1+2=0$ and $1s_2+2s_1+0=0$. By the first equation, $s_1=-2$, and substituting in, we get $s_2=\boxed{4}$.",
    15: "We can see that there are three outcomes, either Carter wins one game and Roger wins the next $2$, Roger wins the first $2$ and Carter wins the $3$rd, or Roger wins the $1$st and $3$rd and Carter wins the $2$nd. Thus, the desired probability is $3\cdot(6/7)^2 * 1/7 = 108/343,$ so $m+n=451$",
    16: "We can square both sides to get $x^2 + 4 + 4/x^2 = 25$. Subtracting 4 from both sides gives us $x^2 + 4/x^2 = 21$.",
    17: "The total distance is 2d, and the total time is d/4 + d/12 = 4d/3. Thus, the average speed is (2d)/(4d/3) = 6 miles per hour.",
    18: "This is a difference of squares, so we can factor it as (225-224)(225+224) = 449.",
    19: "This is a stars and bars problem. The formula for the number of ways to put n identical objects into k distinguishable boxes is n+k-1 choose k-1. Thus, the answer is 8+4-1 choose 4-1 = 165.",
    20: "The area of the hexagon is (3sqrt(3)/2)s^2 and the area of the square is s^2, so the ratio is $3\sqrt3/2$. Thus, a+b+c = 3+3+2 = 8.",
    21: "84 is congruent to 9 mod 15, so we can rewrite the expression as 9^12. Since 9^2 is congruent to 6 mod 15, we can rewrite this as (9^2)^6 =                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            6^6. Since 6^2 is congruent to 6 mod 15, we can rewrite this as (6^2)^3 = 6^3. Since 6^3 is congruent to 6 mod 15, the answer is 6.",
    22: "The circumference is 2pi*5 = 10pi, and the area is pi*5^2 = 25pi, so the sum is 35pi, and n = 35.",
    23: "Notice that ORZX is a cyclic quadrilateral because angles OZR and OXR are both right. Now, we can use Ptolemy’s Theorem. $1*3 + 5*ZX = 4*2\sqrt6$. Thus, $ZX = (\sqrt{384}-3)/5$ and the answer is 384+3+5 = 392.",
    24: "If we graph it out, we will find $6$ intersection points.",
    25: "",
    26: "Since each digit has to be larger than one, we can set the number to be $1111$. The sum of the digits has to be at least $4$ and at most $12$. Now, we can use stars and bars for each sum from $4$ to $12$. Thus, the answer is $3C3 + 4C3 + ... + 11C3 = 12C4$ (By Hockey Stick Identity)$ = 495$. (We don't need to worry about a digit being 10 because 1119 has digit sum of 12 already).",
    27: "We can clearly see that Alice is too expensive and feeding Alice outweights the points that we earn. To clarify this, we get 4 points if we feed Alice because feeding her lets her live $4$ days. Feeding those rations to Muhammad and Carter gives us twice that amount and $8$ points. That is why we wait for Alice to starve on day $4$. Now dealing with Carter and Muhammad, we want to space out their meals as far apard as possible, meaning there are $3$ days of starvation between $2$ meals. Now let's calculate the total. We start with the grace period at the beginning, which is the first three days that all $3$ will survive. $3*3=9$ points for days $1-3$. From that day onwards alice dies and we get $2$ points a day. Feeding Muhammad and Carter on day $4$ lets them survive till day $7$ giving us $8$ points and using up $2$ rations. Similarly, we use the remaining $6$ rations to get $24$ points. $24+8+9 = 41$ total points.",
}

topics_difficulty = {
    1: ["Algebra", 5],
    2: ["Calculus", 30],
    3: ["Combinatorics", 15],
    4: ["Algebra", 1],
    5: ["Geometry", 35],
    6: ["Arithmetic", 10],
    7: ["Arithmetic", 20],
    8: ["Arithmetic", 20],
    9: ["Number Theory", 75],
    10: ["Geometry", 40],
    11: ["Combinatorics", 45],
    12: ["Arithmetic", 25],
    13: ["Number Theory", 50],
    14: ["Algebra", 55],
    15: ["Combinatorics", 30],
    16: ["Algebra", 45],
    17: ["Algebra", 25],
    18: ["Algebra", 10],
    19: ["Combinatorics", 35],
    20: ["Geometry", 25],
    21: ["Number Theory", 40],
    22: ["Geometry", 5],
    23: ["Geometry", 60],
    24: ["Algebra", 35],
    25: ["Geometry", 60],
    26: ["Combinatorics", 60],
    27: ["Logic", 15],
}

questions = {}

# Loop through the question prompts and create Question objects for each question, storing them in the questions dictionary with their ID as the key
for q_id in question_prompts:
    questions[q_id] = Question(
        id=q_id,
        prompt=question_prompts[q_id],
        answer=answers.get(q_id),
        topic=topics_difficulty.get(q_id)[0],
        difficulty=topics_difficulty.get(q_id)[1],
        explanation=solutions.get(q_id)
    )

def return_questions(topic_filter="all", difficulty_lower=None, difficulty_upper=None):
    filtered = {}

    for q_id, q in questions.items():

        # Filter by topic
        if topic_filter != "all" and q.topic != topic_filter:
            continue

        # Filter by difficulty
        if difficulty_lower is not None and q.difficulty < difficulty_lower:
            continue
        
        if difficulty_upper is not None and q.difficulty > difficulty_upper:
            continue

        filtered[q_id] = q

    return filtered