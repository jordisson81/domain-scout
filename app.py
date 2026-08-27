import streamlit as st
import whois
import random

# Page configuration & Futuristic dark/electric blue theme
st.set_page_config(
    page_title="Domain Scout Generator and Finder", 
    page_icon="🌍", 
    layout="wide"
)

# --- CUSTOM FUTURISTIC BLUE STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #070f24;
    }
    h1 {
        color: #00f0ff !important;
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        letter-spacing: -1px;
    }
    h2, h3 {
        color: #38bdf8 !important;
    }
    .description-box {
        background: rgba(15, 23, 42, 0.7);
        border-left: 4px solid #00f0ff;
        padding: 15px 20px;
        border-radius: 0 8px 8px 0;
        color: #94a3b8;
        font-size: 15px;
        line-height: 1.6;
        margin-bottom: 25px;
    }
    .stButton>button {
        background: linear-gradient(135deg, #00f0ff 0%, #0072ff 100%);
        color: #070f24;
        border: none;
        border-radius: 8px;
        font-weight: 800;
        padding: 0.6rem 1.5rem;
        box-shadow: 0 4px 20px rgba(0, 240, 255, 0.4);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(0, 240, 255, 0.6);
    }
    .domain-card {
        background: rgba(13, 27, 62, 0.8);
        border: 1px solid rgba(0, 240, 255, 0.3);
        padding: 12px 18px;
        border-radius: 8px;
        margin-bottom: 10px;
        color: #ffffff;
        font-family: monospace;
        font-size: 16px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
    }
    .social-btn {
        display: inline-block;
        background: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(0, 240, 255, 0.3);
        color: #00f0ff !important;
        padding: 8px 14px;
        border-radius: 6px;
        text-decoration: none;
        font-size: 13px;
        font-weight: 600;
        margin-left: 8px;
        margin-bottom: 8px;
        transition: all 0.2s ease;
    }
    .social-btn:hover {
        background: rgba(0, 240, 255, 0.15);
        border-color: #00f0ff;
        transform: translateY(-2px);
    }
    .donate-btn {
        display: inline-block;
        background: linear-gradient(135deg, #00457C 0%, #0079C1 100%);
        color: #ffffff !important;
        padding: 9px 18px;
        border-radius: 6px;
        text-decoration: none;
        font-size: 14px;
        font-weight: 700;
        box-shadow: 0 4px 15px rgba(0, 121, 193, 0.3);
        transition: all 0.2s ease;
    }
    .donate-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 121, 193, 0.5);
    }
    </style>
""", unsafe_allow_html=True)

# --- HEADER TOP BAR (SOCIAL & DONATE IN ALTO A DESTRA) ---
top_left, top_right = st.columns([2, 3])

with top_left:
    st.title("🌍 Domain Scout Generator and Finder")

with top_right:
    st.markdown("""
    <div style="text-align: right; padding-top: 15px;">
        <a href="https://paypal.me/giordanoP" target="_blank" class="donate-btn">Donate</a>
        <a href="https://facebook.com" target="_blank" class="social-btn">Facebook</a>
        <a href="https://instagram.com" target="_blank" class="social-btn">Instagram</a>
        <a href="https://x.com" target="_blank" class="social-btn">X</a>
        <a href="https://linkedin.com" target="_blank" class="social-btn">LinkedIn</a>
        <a href="https://t.me" target="_blank" class="social-btn">Telegram</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown("### *Next-Gen Matrix Domain Generator & Real-Time Availability Checker*")

st.markdown("""
<div class="description-box">
Welcome to <b>Domain Scout Generator and Finder</b>, the ultimate automated platform designed for entrepreneurs, digital marketers, domain investors, and tech startups. Our advanced <b>matrix domain generator</b> cross-references high-impact keywords, niche-specific prefixes, dynamic modifiers, and premium top-level domains (TLDs) including <i>.com, .io, .ai, .cloud, .gg, .app, .tech, and .it</i>. 
<br><br>
Stop wasting hours searching manually. By utilizing our deep real-time <b>WHOIS availability checker</b>, the system instantly filters through thousands of high-potential brandable combinations to surface clean, catchy, and entirely <b>free domains available for immediate registration</b>. Select your target industry below and let the matrix build your next digital asset.
</div>
""", unsafe_allow_html=True)

st.divider()

# --- MEGA MATRIX DATABASE (COMPLETE WITH ALL SECTORS) ---
mega_matrix = {
    "Gaming, Esports & Streaming": {
        "Esports & Competitive": {
            "core": ["apex", "frag", "clutch", "meta", "ranked", "pro", "esport", "gg", "rush", "epic", "blast", "skill", "play", "core", "zone"],
            "modifiers": ["nexus", "hub", "zone", "arena", "vault", "core", "hq", "base", "lab", "verse", "grid", "net", "play", "gg", "live"],
            "tlds": [".com", ".net", ".io", ".gg", ".app", ".game", ".tech", ".cloud", ".world", ".online", ".co", ".xyz", ".cc"]
        },
        "Multiplayer & Co-op": {
            "core": ["party", "coop", "multi", "team", "sync", "grid", "crew", "squad", "guild", "clan", "raid", "co", "join", "room", "match"],
            "modifiers": ["play", "verse", "world", "net", "hub", "zone", "match", "room", "space", "online", "sync", "go", "hub", "zone", "play"],
            "tlds": [".com", ".io", ".gg", ".net", ".app", ".cloud", ".game", ".space", ".zone", ".co", ".online"]
        },
        "Streaming & Content": {
            "core": ["stream", "clip", "cast", "live", "play", "pixel", "vibe", "pulse", "cam", "media", "show", "talk", "video", "hub", "cast"],
            "modifiers": ["hub", "lab", "tv", "media", "box", "zone", "room", "cast", "pro", "studio", "now", "live", "net", "stream", "go"],
            "tlds": [".com", ".tv", ".io", ".gg", ".net", ".cloud", ".media", ".stream", ".app", ".tech", ".online", ".co"]
        }
    },
    "Automotive, Racing & Logistics": {
        "Racing & Performance": {
            "core": ["speed", "race", "turbo", "drift", "track", "shift", "apex", "grip", "nitro", "drive", "auto", "road", "wheel", "motor", "flow"],
            "modifiers": ["grid", "line", "lab", "hub", "zone", "pro", "tech", "box", "go", "motion", "force", "power", "speed", "track", "fast"],
            "tlds": [".com", ".it", ".net", ".auto", ".race", ".shop", ".tech", ".cloud", ".co", ".world", ".speed", ".drive"]
        },
        "Delivery, Fleet & Logistics": {
            "core": ["fleet", "express", "move", "go", "cargo", "route", "van", "transit", "ship", "deliver", "pack", "load", "fast", "post", "path"],
            "modifiers": ["hub", "pro", "now", "direct", "link", "fast", "box", "path", "depot", "track", "dispatch", "go", "express", "ship", "line"],
            "tlds": [".com", ".it", ".net", ".shop", ".express", ".logistics", ".delivery", ".cloud", ".co", ".world", ".hub"]
        }
    },
    "Tech, AI, Cloud & Cyber": {
        "Artificial Intelligence": {
            "core": ["ai", "neural", "deep", "mind", "bot", "synth", "logic", "cogni", "intel", "smart", "brain", "auto", "gen", "future", "data"],
            "modifiers": ["lab", "hub", "flow", "stack", "pulse", "core", "gen", "sys", "ai", "net", "ware", "craft", "mind", "tech", "hub"],
            "tlds": [".com", ".ai", ".io", ".tech", ".cloud", ".app", ".systems", ".digital", ".network", ".co", ".xyz"]
        },
        "Cloud, Hosting & Infrastructure": {
            "core": ["cloud", "stack", "node", "core", "data", "net", "sync", "mesh", "host", "server", "cluster", "base", "grid", "pulse", "flow"],
            "modifiers": ["lab", "hub", "flow", "box", "io", "base", "net", "server", "pulse", "stack", "space", "cloud", "sys", "net", "host"],
            "tlds": [".com", ".io", ".net", ".cloud", ".tech", ".hosting", ".systems", ".digital", ".co", ".infra", ".online"]
        },
        "Cybersecurity & Privacy": {
            "core": ["guard", "shield", "lock", "safe", "secure", "cyber", "crypt", "wall", "vault", "auth", "key", "defense", "core", "net", "shield"],
            "modifiers": ["net", "hub", "lab", "sys", "pro", "tech", "guard", "defense", "core", "box", "zone", "hq", "safe", "lock", "secure"],
            "tlds": [".com", ".io", ".net", ".cloud", ".security", ".tech", ".digital", ".systems", ".co", ".xyz"]
        }
    },
    "Food, Delivery, Beverage & Fresh": {
        "Frozen, Food & Distribution": {
            "core": ["frost", "cold", "fresh", "bites", "prime", "pure", "box", "meal", "chef", "food", "eat", "tasty", "top", "gourmet", "taste"],
            "modifiers": ["delivery", "express", "hub", "go", "shop", "lab", "direct", "home", "market", "store", "pack", "line", "fresh", "box", "eat"],
            "tlds": [".com", ".it", ".food", ".shop", ".market", ".express", ".delivery", ".cloud", ".co", ".store", ".world"]
        },
        "Beverage, Coffee & Bar": {
            "core": ["brew", "bean", "cup", "sip", "roast", "bar", "juice", "drink", "tonic", "wine", "beer", "water", "fresh", "cafe", "blend"],
            "modifiers": ["lab", "hub", "box", "shop", "club", "bar", "express", "go", "house", "craft", "blend", "spot", "drink", "sip", "roast"],
            "tlds": [".com", ".it", ".shop", ".bar", ".wine", ".club", ".cafe", ".cloud", ".co", ".world", ".store"]
        }
    },
    "Finance, Crypto, FinTech & Web3": {
        "Trading, Wealth & Investments": {
            "core": ["trade", "vault", "yield", "block", "apex", "wealth", "asset", "prime", "fund", "capital", "invest", "stock", "chain", "coin", "vest"],
            "modifiers": ["flow", "vest", "hq", "pulse", "pay", "hub", "dex", "swap", "capital", "base", "net", "pro", "trade", "fund", "wealth"],
            "tlds": [".com", ".io", ".net", ".cloud", ".finance", ".capital", ".money", ".exchange", ".tech", ".co", ".crypto", ".world"]
        },
        "Payments & FinTech": {
            "core": ["pay", "wallet", "cash", "tap", "card", "bill", "fund", "trans", "coin", "credit", "bank", "flow", "money", "fast", "secure"],
            "modifiers": ["hub", "go", "now", "app", "pro", "fast", "secure", "link", "net", "pass", "plus", "direct", "pay", "wallet", "cash"],
            "tlds": [".com", ".io", ".net", ".cloud", ".app", ".pay", ".money", ".finance", ".digital", ".co", ".tech"]
        }
    },
    "E-commerce, Retail & Fashion": {
        "General Store & Urban Market": {
            "core": ["shop", "buy", "deal", "trend", "vibe", "urban", "lux", "cart", "store", "market", "plaza", "mall", "prime", "hub", "go"],
            "modifiers": ["market", "box", "club", "now", "hub", "spot", "place", "zone", "go", "direct", "online", "express", "shop", "store", "deal"],
            "tlds": [".com", ".it", ".shop", ".store", ".cloud", ".market", ".online", ".co", ".world", ".global", ".deals", ".club"]
        },
        "Fashion, Apparel & Luxury": {
            "core": ["wear", "style", "thread", "fit", "wardrobe", "mod", "chic", "textile", "attire", "luxury", "line", "mode", "brand", "studio", "hub"],
            "modifiers": ["lab", "hub", "studio", "brand", "co", "store", "shop", "club", "line", "atelier", "pace", "house", "style", "wear", "fit"],
            "tlds": [".com", ".it", ".shop", ".store", ".luxury", ".style", ".cloud", ".moda", ".co", ".world", ".global"]
        }
    },
    "Health, Fitness, Sport & Wellness": {
        "Gym, Workout & Fitness": {
            "core": ["fit", "gym", "train", "lift", "strong", "active", "pulse", "power", "flex", "muscle", "shape", "body", "sport", "energy", "life"],
            "modifiers": ["hub", "lab", "pro", "zone", "club", "co", "go", "system", "base", "life", "flow", "now", "fit", "train", "active"],
            "tlds": [".com", ".it", ".fit", ".club", ".health", ".sport", ".life", ".cloud", ".co", ".world", ".training"]
        },
        "Team Sports & Athletics": {
            "core": ["ball", "court", "hoop", "team", "league", "play", "match", "draft", "sport", "game", "pitch", "goal", "score", "play", "club"],
            "modifiers": ["hub", "zone", "club", "pro", "net", "hq", "base", "live", "crew", "league", "cup", "field", "team", "sport", "game"],
            "tlds": [".com", ".it", ".net", ".sport", ".team", ".club", ".game", ".cloud", ".world", ".co"]
        }
    },
    "Travel, Hospitality & Real Estate": {
        "Tourism & Hotels": {
            "core": ["trip", "tour", "travel", "fly", "stay", "nomad", "map", "voyage", "escape", "hotel", "desti", "wander", "path", "go", "explore"],
            "modifiers": ["hub", "go", "guide", "box", "spot", "club", "now", "pass", "world", "way", "path", "route", "trip", "tour", "stay"],
            "tlds": [".com", ".it", ".travel", ".io", ".world", ".hotel", ".cloud", ".co", ".guide", ".global", ".escapes"]
        },
        "Real Estate & Living": {
            "core": ["home", "house", "nest", "prop", "estate", "living", "space", "door", "room", "key", "build", "dwell", "place", "base", "hub"],
            "modifiers": ["hub", "lab", "pro", "now", "go", "spot", "base", "key", "finder", "place", "group", "invest", "home", "estate", "living"],
            "tlds": [".com", ".it", ".estate", ".house", ".property", ".land", ".homes", ".cloud", ".co", ".world", ".space"]
        }
    },
    "Pets, Services & Lifestyle": {
        "Pet Care & Animals": {
            "core": ["pet", "paw", "bark", "meow", "fur", "tail", "bone", "feed", "care", "dog", "cat", "vet", "life", "world", "shop"],
            "modifiers": ["hub", "box", "shop", "club", "go", "express", "market", "life", "world", "care", "store", "direct", "pet", "paw", "feed"],
            "tlds": [".com", ".it", ".shop", ".pet", ".world", ".club", ".cloud", ".co", ".care", ".store"]
        },
        "Agency & Business Services": {
            "core": ["growth", "scale", "lead", "brand", "media", "agency", "pulse", "boost", "launch", "rank", "seo", "flow", "pro", "hub", "group"],
            "modifiers": ["lab", "hub", "pro", "studio", "group", "co", "partners", "hq", "base", "net", "sys", "solutions", "agency", "media", "growth"],
            "tlds": [".com", ".it", ".agency", ".digital", ".solutions", ".net", ".consulting", ".experts", ".cloud", ".co", ".global", ".ventures"]
        }
    }
}

# --- SELECTION INTERFACE ---
col_s1, col_s2 = st.columns(2)
with col_s1:
    selected_cat = st.selectbox("📂 Select Macro-Sector", list(mega_matrix.keys()))
with col_s2:
    sub_categories = mega_matrix[selected_cat]
    selected_sub = st.selectbox("🎯 Select Vertical Subcategory", list(sub_categories.keys()))

# --- CASELLA DI TESTO E FLAG ESCLUSIVO ---
st.markdown("### 🔍 Custom Keyword / Specific Name Search")
use_custom_only = st.checkbox("🔒 Search EXCLUSIVELY for custom keyword / name (ignore categories)", value=False)
custom_search = st.text_input("Type a specific word (e.g. festa, club, crypto):", placeholder="Type your custom keyword here...")

sub_data = sub_categories[selected_sub]
core_words = sub_data["core"]
modifiers = sub_data["modifiers"]
tlds = sub_data["tlds"]

st.write("")
if st.button("🚀 Run Deep Matrix Domain Scan", use_container_width=True):
    scan_label = "custom keyword exclusively" if (use_custom_only and custom_search.strip()) else f"'{selected_sub}' categories"
    with st.spinner(f"Scanning deep matrix combinations for {scan_label} across multi-TLD extensions..."):
        
        candidates = set()
        
        if use_custom_only and custom_search.strip():
            clean_custom = custom_search.strip().lower().replace(" ", "")
            candidates.add(clean_custom)
            for m in modifiers:
                candidates.add(f"{clean_custom}{m}")
                candidates.add(f"{m}{clean_custom}")
        else:
            if custom_search.strip():
                clean_custom = custom_search.strip().lower().replace(" ", "")
                candidates.add(clean_custom)
                for m in modifiers:
                    candidates.add(f"{clean_custom}{m}")
                    candidates.add(f"{m}{clean_custom}")
            
            prefixes_extra = ["get", "my", "go", "try", "the", "use", "top", "all", "pro", "net", "e"]
            for c in core_words:
                for m in modifiers:
                    candidates.add(f"{c}{m}")
                    candidates.add(f"{m}{c}")
                for p in prefixes_extra:
                    candidates.add(f"{p}{c}")

        def check_domain(domain_name):
            try:
                w = whois.whois(domain_name)
                if not w.creation_date:
                    return True
                return False
            except Exception:
                return True

        free_results = []
        candidates_list = list(candidates)
        random.shuffle(candidates_list)
        
        max_checks = 120 
        progress_bar = st.progress(0)
        total_steps = min(max_checks, len(candidates_list))
        
        checked = 0
        for name in candidates_list[:max_checks]:
            checked += 1
            progress_bar.progress(checked / total_steps)
            for tld in tlds:
                full_domain = f"{name}{tld}"
                if len(full_domain) <= 20:
                    if check_domain(full_domain):
                        free_results.append(full_domain)
                        if len(free_results) >= 50:
                            break
            if len(free_results) >= 50:
                break
                
        progress_bar.empty()
        
        # Salviamo i risultati nello state per i filtri TLD
        st.session_state["free_results"] = free_results

# --- GESTIONE FILTRO DINAMICO PER ESTENSIONE (TLD) ---
if "free_results" in st.session_state and st.session_state["free_results"]:
    all_results = st.session_state["free_results"]
    
    # Estraiamo tutte le estensioni uniche trovate nei risultati correnti
    found_tlds = sorted(list(set("." + dom.split(".", 1)[1] for dom in all_results if "." in dom)))
    
    st.markdown("### 💎 Available Domains Discovered")
    
    # Mostriamo i selettori a spunta per filtrare le estensioni
    st.markdown("#### ⚙️ Filter by TLD Extension:")
    filter_cols = st.columns(len(found_tlds) if len(found_tlds) > 0 else 1)
    
    selected_tlds = []
    for i, tld in enumerate(found_tlds):
        col_idx = i % len(filter_cols)
        with filter_cols[col_idx]:
            if st.checkbox(tld, value=True, key=f"filter_{tld}"):
                selected_tlds.append(tld)
                
    # Filtriamo i domini in base alle estensioni spuntate
    filtered_results = [dom for dom in all_results if any(dom.endswith(tld) for tld in selected_tlds)]
    
    st.write("")
    if filtered_results:
        st.success(f"Showing {len(filtered_results)} of {len(all_results)} available domains based on selected filters.")
        
        c1, c2, c3 = st.columns(3)
        for index, dom in enumerate(filtered_results):
            target_col = c1 if index % 3 == 0 else (c2 if index % 3 == 1 else c3)
            with target_col:
                st.markdown(f'<div class="domain-card">✅ <b>{dom}</b></div>', unsafe_allow_html=True)
    else:
        st.warning("No domains match the selected extension filters. Please check at least one extension above.")

elif "free_results" in st.session_state and not st.session_state["free_results"]:
    st.markdown("### 💎 Available Domains Discovered")
    st.info("No available domains found in this batch. Click again to generate and scan a fresh set of combinations!")

# --- FOOTER & POPUP MODAL DIALOG PER LE POLICY ---
st.divider()

@st.dialog("⚖️ Terms of Service & Privacy Policy")
def show_policies_dialog():
    st.markdown("""
    ### Privacy Policy & Terms of Service
    
    * **Real-Time WHOIS Queries:** Availability statuses are fetched dynamically via public registry records. Minor discrepancies can occasionally occur due to registrar cache sync intervals.
    * **No Trademark Guarantee:** Finding an available domain name does not guarantee exclusive legal ownership or trademark protection. Users are advised to verify trademark registries before commercial launch.
    * **Anonymous Searching:** Domain Scout Generator and Finder does not store, share, or track user search terms or custom queries. All lookups are executed anonymously.
    * **Support & Contact:** For any technical inquiries, feedback, or assistance, please reach out directly to our team at <a href='mailto:support@latencybenchmark.com' style='color: #00f0ff;'>support@latencybenchmark.com</a>.
    """, unsafe_allow_html=True)
    if st.button("Close Policy Window"):
        st.rerun()

col_f1, col_f2 = st.columns([3, 1])
with col_f1:
    st.markdown("<p style='color: #64748b; font-size: 13px; margin: 0;'>© 2026 Domain Scout Generator and Finder. All rights reserved.</p>", unsafe_allow_html=True)
    st.markdown("<p style='color: #64748b; font-size: 13px; margin: 5px 0 0 0;'>Technical Support: <a href='mailto:support@latencybenchmark.com' style='color: #00f0ff; text-decoration: none;'>support@latencybenchmark.com</a></p>", unsafe_allow_html=True)

with col_f2:
    if st.button("⚖️ View Legal & Policy"):
        show_policies_dialog()