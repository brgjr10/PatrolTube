import re

KNOWN_OHIO_CITIES = [
    "Akron", "Alliance", "Amherst", "Ashland", "Ashtabula", "Athens", "Aurora", 
    "Avon", "Avon Lake", "Barberton", "Bay Village", "Beachwood", "Beavercreek", 
    "Bedford", "Bedford Heights", "Bellbrook", "Bellefontaine", "Bellevue", 
    "Belpre", "Berea", "Bexley", "Blue Ash", "Bowling Green", "Brecksville", 
    "Broadview Heights", "Brook Park", "Brooklyn", "Brookville", "Brunswick", 
    "Bryan", "Bucyrus", "Cambridge", "Campbell", "Canal Fulton", "Canal Winchester", 
    "Canfield", "Canton", "Carlisle", "Celina", "Centerville", "Chardon", 
    "Cheviot", "Chillicothe", "Cincinnati", "Circleville", "Clayton", "Cleveland", 
    "Cleveland Heights", "Clyde", "Columbiana", "Columbus", "Conneaut", 
    "Cortland", "Coshocton", "Cuyahoga Falls", "Dayton", "Deer Park", "Defiance", 
    "Delaware", "Delphos", "Dover", "Dublin", "East Cleveland", "East Liverpool", 
    "Eastlake", "Eaton", "Elyria", "Englewood", "Euclid", "Fairborn", "Fairfield", 
    "Fairlawn", "Fairview Park", "Findlay", "Forest Park", "Fostoria", "Franklin", 
    "Fremont", "Gahanna", "Galion", "Garfield Heights", "Geneva", "Germantown", 
    "Girard", "Grandview Heights", "Green", "Greenville", "Grove City", 
    "Groveport", "Hamilton", "Harrison", "Heath", "Highland Heights", "Hilliard", 
    "Huber Heights", "Hudson", "Huron", "Independence", "Ironton", "Jackson", 
    "Johnstown", "Kenting", "Kering", "Kettering", "Kirtland", "Lakewood", 
    "Lancaster", "Lebanon", "Lima", "Logan", "London", "Lorain", "Louisville", 
    "Loveland", "Lyndhurst", "Macedonia", "Madeira", "Mansfield", "Maple Heights", 
    "Marietta", "Marion", "Martins Ferry", "Marysville", "Mason", "Massillon", 
    "Maumee", "Mayfield Heights", "Medina", "Mentor", "Mentor-on-the-Lake", 
    "Miamisburg", "Middleburg Heights", "Middletown", "Milford", "Monroe", 
    "Montgomery", "Moraine", "Mount Healthy", "Mount Vernon", "Munroe Falls", 
    "Napoleon", "Nelsonville", "New Albany", "New Carlisle", "New Lexington", 
    "New Philadelphia", "Newark", "Niles", "North Canton", "North College Hill", 
    "North Olmsted", "North Ridgeville", "North Royalton", "Northwood", "Norton", 
    "Norwalk", "Norwood", "Oakwood", "Oberlin", "Obetz", "Olmsted Falls", 
    "Ontario", "Oregon", "Orrville", "Oxford", "Painesville", "Parma", 
    "Parma Heights", "Pataskala", "Pepper Pike", "Perrysburg", "Pickerington", 
    "Piqua", "Plain City", "Port Clinton", "Portsmouth", "Powell", "Ravenna", 
    "Reading", "Reynoldsburg", "Richmond Heights", "Rittman", "Riverside", 
    "Rocky River", "Rossford", "St. Clairsville", "St. Marys", "Salem", 
    "Sandusky", "Seven Hills", "Shaker Heights", "Sharonville", "Sheffield Lake", 
    "Shelby", "Sidney", "Solon", "South Euclid", "South Russell", "Springboro", 
    "Springdale", "Springfield", "Steubenville", "Stow", "Strongsville", 
    "Struthers", "Sunbury", "Sylvania", "Tallmadge", "Tiffin", "Tipp City", 
    "Toledo", "Toronto", "Trenton", "Trotwood", "Troy", "Uhrichsville", 
    "Union", "University Heights", "Upper Arlington", "Urbana", "Van Wert", 
    "Vandalia", "Vermilion", "Wadsworth", "Wapakoneta", "Warren", 
    "Warrensville Heights", "Washington Court House", "Wauseon", "Waverly", 
    "Wellston", "West Carrollton", "Westerville", "Westlake", "Whitehall", 
    "Wickliffe", "Willard", "Willoughby", "Willoughby Hills", "Willowick", 
    "Wilmington", "Wooster", "Worthington", "Wyoming", "Xenia", "Yellow Springs", 
    "Youngstown", "Zanesville"
]

KNOWN_OHIO_COUNTIES = [
    "Adams", "Allen", "Ashland", "Ashtabula", "Athens", "Auglaize", "Belmont", 
    "Brown", "Butler", "Carroll", "Champaign", "Clark", "Clermont", "Clinton", 
    "Columbiana", "Coshocton", "Crawford", "Cuyahoga", "Darke", "Defiance", 
    "Delaware", "Erie", "Fairfield", "Fayette", "Franklin", "Fulton", "Gallia", 
    "Geauga", "Greene", "Guernsey", "Hamilton", "Hancock", "Hardin", "Harrison", 
    "Henry", "Highland", "Hocking", "Holmes", "Huron", "Jackson", "Jefferson", 
    "Knox", "Lake", "Lawrence", "Licking", "Logan", "Lorain", "Lucas", "Madison", 
    "Mahoning", "Marion", "Medina", "Meigs", "Mercer", "Miami", "Monroe", 
    "Montgomery", "Morgan", "Morrow", "Muskingum", "Noble", "Ottawa", "Paulding", 
    "Perry", "Pickaway", "Pike", "Portage", "Preble", "Putnam", "Richland", 
    "Ross", "Sandusky", "Scioto", "Seneca", "Shelby", "Stark", "Summit", 
    "Trumbull", "Tuscarawas", "Union", "Van Wert", "Vinton", "Warren", 
    "Washington", "Wayne", "Williams", "Wood", "Wyandot"
]

KNOWN_STATE_AGENCIES = [
    "Ohio State Highway Patrol",
    "Ohio State Police",
    "OSHP",
    "Ohio BCI",
    "Bureau of Criminal Investigation",
    "Ohio Department of Public Safety",
    "ODPS",
    "Ohio PD",
    "Ohio Attorney General's Office",
    "Ohio Department of Public Safety"
]

BODY_CAM_KEYWORDS = [
    "body cam", "bodycam", "body camera", "bwc", "body worn camera",
    "patrol cam", "officer cam", "police cam", "on-body camera"
]

DASH_CAM_KEYWORDS = [
    "dash cam", "dashcam", "dashboard camera", "in-car camera", "cruiser cam",
    "patrol car camera", "dash camera", "windshield cam", "in car camera"
]

GENERIC_POLICE_KEYWORDS = [
    "traffic stop", "arrest footage", "police footage", "law enforcement footage",
    "officer footage", "police video", "deputy footage", "sheriff footage"
]

# Ohio shares a county and a city name with nearly every other state, so a bare
# substring match confidently attributed "Madison County, Wisconsin" to Ohio
# with a numeric percentage the UI presents as authoritative. A state named in
# the same phrase as the county ("<county> county, <state>") therefore wins over
# the county list. The guard is deliberately phrase-scoped: these blobs are long
# news descriptions that mention unrelated states in passing, and a whole-text
# scan threw away genuine Ohio footage. PATROLTUBE-014.
NON_OHIO_STATES = [
    "Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado",
    "Connecticut", "Delaware", "Florida", "Georgia", "Hawaii", "Idaho",
    "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", "Maine",
    "Maryland", "Massachusetts", "Michigan", "Minnesota", "Mississippi",
    "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey",
    "New Mexico", "New York", "North Carolina", "North Dakota", "Oklahoma",
    "Oregon", "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota",
    "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington",
    "West Virginia", "Wisconsin", "Wyoming", "District of Columbia"
]
NON_OHIO_STATE_ALT = "|".join(NON_OHIO_STATES)

# "OH" only abbreviates Ohio when it is written the way a state abbreviation is
# written — caps, or in an address ("Springfield, OH", "OH 43115"). A lowercase
# standalone "oh" is the interjection, which is why is_ohio_location("oh")
# returned True.
OH_ABBREVIATION_RE = re.compile(r",\s*oh\b|\boh\s+\d{5}\b", re.IGNORECASE)
OH_ABBREVIATION_CAPS_RE = re.compile(r"\bOH\b")


def _is_ohio_abbreviation(text: str) -> bool:
    return bool(OH_ABBREVIATION_RE.search(text) or OH_ABBREVIATION_CAPS_RE.search(text))

# "Ohio" plus any of these used to be a bare substring test, so "pd" matched
# "updated" and "rapid" and handed +70 to unrelated footage.
OHIO_ENTITY_KEYWORDS_RE = re.compile(r"\b(police|sheriff|department|pd|sheriff's office)\b")

_PLACE_STATE_PATTERNS: dict[str, re.Pattern] = {}


def _place_belongs_to_another_state(text_lower: str, place: str) -> bool:
    pattern = _PLACE_STATE_PATTERNS.get(place)
    if pattern is None:
        pattern = re.compile(
            re.escape(place) + r"[,\s]+(?:county[,\s]+)?(?:" + NON_OHIO_STATE_ALT + r")\b",
            re.IGNORECASE,
        )
        _PLACE_STATE_PATTERNS[place] = pattern
    return bool(pattern.search(text_lower))

def find_matched_ohio_cities(text: str) -> list[str]:
    text_lower = text.lower()
    matched = []
    for city in KNOWN_OHIO_CITIES:
        city_lower = city.lower()
        if city_lower not in text_lower:
            continue
        if not _place_belongs_to_another_state(text_lower, city_lower):
            matched.append(city)
    return matched

def is_ohio_location(text: str) -> bool:
    text_lower = text.lower()
    # Check cities
    for city in KNOWN_OHIO_CITIES:
        city_lower = city.lower()
        if city_lower in text_lower and not _place_belongs_to_another_state(text_lower, city_lower):
            return True
    # Check counties with "County"
    has_county = "county" in text_lower
    for county in KNOWN_OHIO_COUNTIES:
        county_lower = county.lower()
        if county_lower not in text_lower:
            continue
        if _place_belongs_to_another_state(text_lower, county_lower):
            continue
        if has_county or f"{county_lower} county" in text_lower:
            return True
    # Direct Ohio references
    if _is_ohio_abbreviation(text):
        return True
    if "ohio" in text_lower:
        return True
    return False

def is_ohio_police_entity(text: str) -> bool:
    text_lower = text.lower()
    for agency in KNOWN_STATE_AGENCIES:
        if agency.lower() in text_lower:
            return True
    # Check for "Ohio" + police/sheriff/department patterns
    if "ohio" in text_lower and OHIO_ENTITY_KEYWORDS_RE.search(text_lower):
        return True
    # Check for city + police/sheriff for known Ohio cities
    for city in KNOWN_OHIO_CITIES:
        city_lower = city.lower()
        if not re.search(f"{city_lower} (county )?(police|sheriff|department|pd|office)", text_lower):
            continue
        if not _place_belongs_to_another_state(text_lower, city_lower):
            return True
    # Check for Ohio counties with sheriff
    for county in KNOWN_OHIO_COUNTIES:
        county_lower = county.lower()
        if not re.search(f"{county_lower} (county )?(sheriff|police|department|highway|hp)", text_lower):
            continue
        if not _place_belongs_to_another_state(text_lower, county_lower):
            return True
    return False

def is_body_cam_or_dash_cam(text: str) -> bool:
    text_lower = text.lower()
    # Body cam
    for kw in BODY_CAM_KEYWORDS:
        if kw in text_lower:
            return True
    # Dash cam
    for kw in DASH_CAM_KEYWORDS:
        if kw in text_lower:
            return True
    # Generic police footage (more lenient)
    for kw in GENERIC_POLICE_KEYWORDS:
        if kw in text_lower:
            return True
    return False

def calculate_ohio_confidence(video: dict) -> tuple[float, float, str, list[str]]:
    """Returns confidence scores, match reason, and matched city names."""
    title = video.get("title", "")
    description = video.get("description", "")
    channel = video.get("channel", "") or video.get("uploader", "")
    
    combined = f"{title} {description} {channel}"
    
    ohio_score = 0.0
    reasons = []
    matched_cities = find_matched_ohio_cities(combined)
    
    # Strong Ohio signals
    if is_ohio_police_entity(combined):
        ohio_score += 70
        reasons.append("Matches known Ohio police entity")
    
    # City match gets a +30 bonus with city-specific reason
    if matched_cities:
        ohio_score += 30
        reasons.append(f"Ohio city identified: {', '.join(matched_cities)}")
    elif is_ohio_location(combined):
        ohio_score += 30
        reasons.append("Ohio location identified")
    
    # Weak but supportive
    if "ohio" in combined.lower() or _is_ohio_abbreviation(combined):
        ohio_score += 15
        reasons.append("Ohio reference found")
    
    ohio_score = min(ohio_score, 100.0)
    
    # Cap at 100 and also evaluate body cam/dash cam presence
    cam_score = 0.0

    if is_body_cam_or_dash_cam(combined):
        cam_score = 100.0

    return ohio_score, cam_score, "; ".join(reasons), matched_cities
