"""
Non-diagnostic health information knowledge base.
Every entry gives general, educational guidance ONLY — no diagnosis,
no medication dosing, no definitive medical claims. Every entry ends
by pointing the user toward professional care.

Structured as (topic, keywords, response) so it can be swapped for a
real medical-content API/dataset later without touching the retrieval
or UI layers.
"""

KB = [
    {
        "topic": "Fever",
        "keywords": "fever high temperature hot body temperature chills",
        "answer": (
            "A fever is your body's natural response to infection or illness. "
            "General self-care while you arrange to see a doctor: rest, drink "
            "plenty of fluids, and dress lightly. A fever that is very high, "
            "lasts more than 2-3 days, or comes with severe symptoms (stiff "
            "neck, difficulty breathing, confusion) needs urgent medical "
            "attention — please visit a nearby health center."
        ),
        "urgent_flags": ["difficulty breathing", "stiff neck", "confusion", "seizure"],
    },
    {
        "topic": "Cough and Cold",
        "keywords": "cough cold sore throat runny nose congestion sneezing",
        "answer": (
            "Coughs and colds are usually caused by common viral infections and "
            "often ease within one to two weeks. Rest, warm fluids, and steam "
            "inhalation can help with comfort. If the cough lasts more than "
            "3 weeks, brings up blood, or comes with chest pain or breathlessness, "
            "please get checked by a doctor promptly."
        ),
        "urgent_flags": ["blood", "chest pain", "breathless"],
    },
    {
        "topic": "Diarrhea",
        "keywords": "diarrhea loose motion stomach upset dehydration vomiting",
        "answer": (
            "Diarrhea is often caused by infection or food/water contamination. "
            "The most important general step is staying hydrated — oral "
            "rehydration solution (ORS) or clean fluids with small sips "
            "frequently. If there is blood in stool, high fever, signs of "
            "dehydration (very little urine, dizziness), or it lasts more than "
            "2 days, please see a doctor immediately — this can be serious, "
            "especially in children and the elderly."
        ),
        "urgent_flags": ["blood", "dehydration", "child", "infant"],
    },
    {
        "topic": "Headache",
        "keywords": "headache head pain migraine pressure",
        "answer": (
            "Headaches are commonly caused by stress, dehydration, poor sleep, "
            "or eye strain. Resting in a quiet, dark space and staying "
            "hydrated often helps. A sudden, severe headache unlike any before, "
            "or one with vision changes, weakness, or confusion, needs "
            "emergency care right away."
        ),
        "urgent_flags": ["sudden", "severe", "vision", "weakness", "confusion"],
    },
    {
        "topic": "Skin Rash",
        "keywords": "skin rash itching allergy redness swelling",
        "answer": (
            "Skin rashes can result from allergies, infections, or irritants. "
            "Keeping the area clean and avoiding known irritants is a general "
            "first step. A rash that spreads quickly, blisters, or comes with "
            "fever or breathing trouble should be seen by a doctor without delay."
        ),
        "urgent_flags": ["spreading", "breathing", "swelling of face"],
    },
    {
        "topic": "Body Pain / Weakness",
        "keywords": "body pain weakness fatigue tiredness joint pain muscle pain",
        "answer": (
            "General body aches can come from overexertion, poor sleep, "
            "infection, or nutritional gaps. Rest, hydration, and balanced "
            "meals often help. Persistent weakness, pain that doesn't improve, "
            "or pain with swelling or fever should be evaluated by a doctor."
        ),
        "urgent_flags": ["chest", "one-sided weakness", "sudden"],
    },
    {
        "topic": "Pregnancy Care",
        "keywords": "pregnancy pregnant maternal care prenatal antenatal",
        "answer": (
            "Regular prenatal check-ups are important throughout pregnancy for "
            "both maternal and child health. General care includes balanced "
            "nutrition, adequate rest, and attending scheduled check-ups. Any "
            "bleeding, severe pain, or reduced baby movement needs immediate "
            "medical attention — please go to the nearest health center."
        ),
        "urgent_flags": ["bleeding", "severe pain", "reduced movement", "in labor", "labour pain"],
    },
    {
        "topic": "Child Health",
        "keywords": "child baby infant vaccination growth immunization",
        "answer": (
            "Regular immunization and growth check-ups are key parts of "
            "child healthcare. Keep a record of vaccination dates and "
            "milestones. If a child has high fever, refuses to eat/drink, "
            "is unusually drowsy, or has breathing difficulty, seek medical "
            "help immediately."
        ),
        "urgent_flags": ["breathing", "drowsy", "not eating"],
    },
    {
        "topic": "Mental Wellbeing",
        "keywords": "stress anxiety worry sad mental health sleep problems",
        "answer": (
            "Feelings of stress or low mood are common and support is "
            "available. General steps that can help: regular sleep, talking "
            "to someone you trust, and light physical activity. If feelings "
            "are overwhelming, persistent, or affecting daily life, speaking "
            "with a health professional or counselor is strongly recommended."
        ),
        "urgent_flags": ["hopeless", "self harm", "suicide"],
    },
    {
        "topic": "Bites and Stings",
        "keywords": "snake bite snakebite scorpion sting insect bite spider bite dog bite animal bite",
        "answer": (
            "For any snake bite, scorpion sting, or serious animal bite: stay "
            "calm and keep the affected limb still and below heart level, "
            "remove tight clothing, rings, or jewelry near the area, and get "
            "to a hospital immediately. Do not cut the wound, try to suck out "
            "venom, apply ice, or use a tourniquet — these can cause more "
            "harm. Try to remember the animal's appearance for the medical "
            "team, but do not delay travel to try to catch or kill it."
        ),
        "urgent_flags": ["snake bite", "snakebite", "scorpion", "spider bite", "dog bite"],
    },
    {
        "topic": "Minor Cuts and Wounds",
        "keywords": "cut wound injury bleeding bruise",
        "answer": (
            "For minor cuts: clean the wound with clean water, apply gentle "
            "pressure to stop bleeding, and cover with a clean cloth or "
            "bandage. Deep wounds, wounds that won't stop bleeding, animal "
            "bites, or signs of infection (increasing redness, pus, fever) "
            "need prompt medical attention."
        ),
        "urgent_flags": ["deep", "won't stop bleeding", "animal bite", "infection"],
    },
    {
        "topic": "Burns",
        "keywords": "burn scald fire injury hot water burn",
        "answer": (
            "For a minor burn: cool the area under clean running water for "
            "10-20 minutes, remove tight items near the burn before it "
            "swells, and cover loosely with a clean, non-stick cloth. Do not "
            "apply ice, butter, or toothpaste. Large burns, burns on the "
            "face/hands/genitals, burns that blister heavily, or electrical/"
            "chemical burns need emergency care right away."
        ),
        "urgent_flags": ["severe burn", "large burn", "electrical burn", "chemical burn", "face"],
    },
    {
        "topic": "Diabetes (General Awareness)",
        "keywords": "diabetes sugar blood sugar high sugar thirst frequent urination",
        "answer": (
            "Diabetes is a long-term condition where the body has trouble "
            "regulating blood sugar. Common general habits that help overall "
            "are balanced meals, regular activity, and routine checkups if "
            "you're at risk (family history, excess weight). Extreme thirst, "
            "frequent urination, unexplained weight loss, or confusion/"
            "fainting in someone known to have diabetes needs prompt medical "
            "evaluation — a blood sugar test at a clinic is the only way to "
            "confirm it."
        ),
        "urgent_flags": ["fainting", "confusion", "unconscious"],
    },
    {
        "topic": "High Blood Pressure",
        "keywords": "blood pressure hypertension bp high pressure",
        "answer": (
            "Blood pressure can only be confirmed with a proper measurement "
            "at a clinic, so a check-up is the right first step if you're "
            "concerned. General supportive habits include reducing excess "
            "salt, staying active, and managing stress. A severe headache "
            "with blurred vision, chest pain, or shortness of breath in "
            "someone with known high blood pressure needs emergency care."
        ),
        "urgent_flags": ["severe headache", "chest pain", "blurred vision", "shortness of breath"],
    },
    {
        "topic": "Malaria",
        "keywords": "malaria mosquito fever chills sweating",
        "answer": (
            "Malaria is spread by mosquito bites and can cause cycles of high "
            "fever, chills, and sweating. It needs a blood test to confirm — "
            "please visit a clinic promptly if you have these symptoms, "
            "especially in mosquito-prone areas. Using mosquito nets and "
            "repellents, and clearing standing water near homes, helps "
            "prevent it. Repeated vomiting, confusion, or extreme weakness "
            "alongside fever needs urgent hospital care."
        ),
        "urgent_flags": ["confusion", "repeated vomiting", "extreme weakness", "unconscious"],
    },
    {
        "topic": "Dengue",
        "keywords": "dengue mosquito fever joint pain rash platelet",
        "answer": (
            "Dengue is a mosquito-borne illness that can cause high fever, "
            "severe joint/muscle pain, and rash. It requires a blood test to "
            "confirm and monitor — please see a doctor if you suspect it, "
            "especially during monsoon season. Stay well-hydrated and avoid "
            "medicines like aspirin/ibuprofen unless a doctor advises them. "
            "Bleeding gums, severe abdominal pain, persistent vomiting, or "
            "difficulty breathing needs emergency care immediately."
        ),
        "urgent_flags": ["bleeding gums", "abdominal pain", "persistent vomiting", "difficulty breathing"],
    },
    {
        "topic": "Tuberculosis (TB) Awareness",
        "keywords": "tuberculosis tb cough weeks weight loss night sweats",
        "answer": (
            "TB is a treatable infection, most often affecting the lungs, "
            "usually spread through prolonged close contact. Key warning "
            "signs are a cough lasting more than 2-3 weeks, unexplained "
            "weight loss, night sweats, or coughing up blood — these need "
            "evaluation and a sputum test at a health center. TB treatment "
            "is available free of cost at government health facilities in "
            "India; completing the full course is important even after "
            "feeling better."
        ),
        "urgent_flags": ["coughing up blood", "severe weight loss"],
    },
    {
        "topic": "Anemia and Nutrition",
        "keywords": "anemia weakness pale nutrition diet iron deficiency",
        "answer": (
            "Feeling tired, looking pale, or getting breathless easily can be "
            "linked to low iron/nutrition levels, which a simple blood test "
            "can check. Iron-rich foods (leafy greens, jaggery, legumes) and "
            "a balanced diet generally help, and community health workers "
            "often provide iron supplements for pregnant women and children. "
            "Severe paleness, fainting, or rapid heartbeat needs a doctor's "
            "evaluation."
        ),
        "urgent_flags": ["fainting", "rapid heartbeat", "severe paleness"],
    },
    {
        "topic": "Eye Problems",
        "keywords": "eye pain redness vision itching eye infection eye injury",
        "answer": (
            "Mild eye redness or itching (often from dust, allergy, or minor "
            "infection) can be helped by avoiding rubbing the eye and rinsing "
            "gently with clean water. Sudden vision loss, severe eye pain, an "
            "eye injury, or a chemical splash in the eye needs urgent care — "
            "for chemical exposure, rinse continuously with clean water for "
            "several minutes while heading to a hospital."
        ),
        "urgent_flags": ["sudden vision loss", "eye injury", "chemical", "severe eye pain"],
    },
    {
        "topic": "Heat Exhaustion / Heat Stroke",
        "keywords": "heat stroke heat exhaustion sunstroke overheating summer dizziness",
        "answer": (
            "In hot weather, heavy sweating, dizziness, and weakness can "
            "signal heat exhaustion — move to shade, sip water/ORS, and rest. "
            "Heat stroke is a medical emergency: hot dry skin, confusion, "
            "very high body temperature, or fainting in hot weather needs "
            "immediate cooling (wet cloths, fanning) while getting to a "
            "hospital right away."
        ),
        "urgent_flags": ["confusion", "fainting", "hot dry skin", "very high temperature"],
    },
    {
        "topic": "Menstrual Health",
        "keywords": "menstrual period cramps irregular periods menstruation",
        "answer": (
            "Menstrual cramps and mild irregularity are common and can often "
            "be eased with rest, a warm compress, and light activity. "
            "Very heavy bleeding (soaking through protection every hour), "
            "severe pain that stops daily activities, or periods that stop "
            "unexpectedly for a long time are worth discussing with a doctor "
            "or health worker."
        ),
        "urgent_flags": ["very heavy bleeding", "severe pain", "fainting"],
    },
]

# Critical red-flag phrases that must trigger the urgency banner even when
# no KB topic matches the query (e.g. "snake bite" alone, before it was
# added as a topic above, or emergencies with no dedicated KB entry at
# all). check_urgency() scans this list independently of retrieve(), so a
# genuine emergency is never silently dropped just because TF-IDF couldn't
# find a matching topic.
GLOBAL_EMERGENCY_KEYWORDS = [
    "snake bite", "snakebite", "unconscious", "unresponsive",
    "not breathing", "can't breathe", "cant breathe", "choking",
    "chest pain", "heart attack", "stroke", "severe bleeding",
    "won't stop bleeding", "seizure", "fit", "poisoning", "poisoned",
    "overdose", "suicide", "self harm", "in labor", "labour pain",
    "anaphylaxis", "allergic reaction", "drowning", "electric shock",
    "severe burn", "heat stroke",
]

EMERGENCY_CONTACTS = {
    "National Ambulance": "108",
    "National Emergency Number": "112",
    "Women's Helpline": "181",
    "Child Helpline": "1098",
}

DISCLAIMER = (
    "⚕️ This assistant provides general health information only. "
    "It does not diagnose conditions or prescribe treatment. "
    "For any medical concern, please consult a qualified doctor."
)
