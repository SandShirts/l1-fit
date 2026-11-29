import json, datetime, urllib.request
from zoneinfo import ZoneInfo
TOPIC = "l1fit-50cf102219"
APP = "https://sandshirts.github.io/l1-fit/"
MSGS = {
 "morning": [
  "Good morning. Win today one meal at a time. Breakfast day or shake day?",
  "New day, clean slate. Plan your food before the day plans it for you.",
  "Big day? Eat on plan and you'll have more energy for it, not less.",
  "Today counts. Drink a big glass of water and open L1 Fit.",
  "Is today a workout day? Put it in the calendar like a court date."
 ],
 "eleven": [
  "11:00 check: this is your weak hour. Shake or snack, not a drive-thru.",
  "Craving lunch? Grab the shake, string cheese or jerky. 2 minutes, done.",
  "The urge to sneak lunch passes in about 10 minutes. Drink water and hold.",
  "You planned for this moment. Stick to the plan.",
  "Hungry at 11? Have your planned lunch snack. That's what it's there for."
 ],
 "five": [
  "Dinner soon. Weigh your portions, eat slowly, put the fork down between bites.",
  "Don't arrive at dinner starving. Have water now and eat what's on the plan.",
  "One plate. No seconds. Check how many calories you have left in the app.",
  "If you're eating out tonight, open Smart Orders before you order.",
  "Fill half the plate with vegetables first."
 ],
 "nine": [
  "9:00 check: kitchen's closed except your planned evening snack. Weigh in before bed and log it.",
  "Before bed: step on the scale and log it in L1 Fit. Same time every night.",
  "Night cravings are habit, not hunger. Diet iced tea, then bed. Log your weight.",
  "Proud of today? Log your weight and get some sleep. Sleep helps you lose.",
  "Evening snack only if it's planned. Then weigh in and call it a day."
 ]
}
SLOTS = [((7,30),"morning","Good morning"),((11,0),"eleven","11:00 check"),((17,0),"five","Dinner check"),((21,0),"nine","Bedtime check")]
now = datetime.datetime.now(ZoneInfo("America/New_York"))
mins = now.hour*60 + now.minute
for (h,m),key,title in SLOTS:
    if 0 <= mins - (h*60+m) < 50:
        L = MSGS[key]; msg = L[now.timetuple().tm_yday % len(L)]
        req = urllib.request.Request("https://ntfy.sh/"+TOPIC, data=msg.encode(), method="POST",
              headers={"Title": "L1 Fit: "+title, "Click": APP, "Tags": "muscle", "Priority": "high" if key=="eleven" else "default"})
        urllib.request.urlopen(req, timeout=20); print("sent", key)
        break
else:
    print("no slot now", now)
