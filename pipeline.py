"""
User Data Reporting System
Systems Integration Mini Project

Pipeline: API → JSON → XML → XSLT → HTML Report
API Source: https://jsonplaceholder.typicode.com/users

NOTE: The JSON data below is the exact payload returned by the API.
      In a live environment, the fetch_users() function retrieves it
      over the network; here we embed it to run offline.
"""

import json
import requests
from lxml import etree

# ─────────────────────────────────────────────
# STEP 1 — Fetch JSON from API
# ─────────────────────────────────────────────

FALLBACK_DATA = [
  {"id":1,"name":"Leanne Graham","username":"Bret","email":"Sincere@april.biz","address":{"street":"Kulas Light","suite":"Apt. 556","city":"Gwenborough","zipcode":"92998-3874","geo":{"lat":"-37.3159","lng":"81.1496"}},"phone":"1-770-736-0988 x56442","website":"hildegard.org","company":{"name":"Romaguera-Crona","catchPhrase":"Multi-layered client-server neural-net","bs":"harness real-time e-markets"}},
  {"id":2,"name":"Ervin Howell","username":"Antonette","email":"Shanna@melissa.tv","address":{"street":"Victor Plains","suite":"Suite 879","city":"Wisokyburgh","zipcode":"90566-7771","geo":{"lat":"-43.9509","lng":"-34.4618"}},"phone":"010-692-6593 x09125","website":"anastasia.net","company":{"name":"Deckow-Crist","catchPhrase":"Proactive didactic contingency","bs":"synergize scalable supply-chains"}},
  {"id":3,"name":"Clementine Bauch","username":"Samantha","email":"Nathan@yesenia.net","address":{"street":"Douglas Extension","suite":"Suite 847","city":"McKenziehaven","zipcode":"59590-4157","geo":{"lat":"-68.6102","lng":"-47.0653"}},"phone":"1-463-123-4447","website":"ramiro.info","company":{"name":"Romaguera-Jacobson","catchPhrase":"Face to face bifurcated interface","bs":"e-enable strategic applications"}},
  {"id":4,"name":"Patricia Lebsack","username":"Karianne","email":"Julianne.OConner@kory.org","address":{"street":"Hoeger Mall","suite":"Apt. 692","city":"South Elvis","zipcode":"53919-4257","geo":{"lat":"29.4572","lng":"-164.2990"}},"phone":"493-170-9623 x156","website":"kale.biz","company":{"name":"Robel-Corkery","catchPhrase":"Multi-tiered zero tolerance productivity","bs":"transition cutting-edge web services"}},
  {"id":5,"name":"Chelsey Dietrich","username":"Kamren","email":"Lucio_Hettinger@annie.ca","address":{"street":"Skiles Walks","suite":"Suite 351","city":"Roscoeview","zipcode":"33263","geo":{"lat":"-31.8129","lng":"62.5342"}},"phone":"(254)954-1289","website":"demarco.info","company":{"name":"Keebler LLC","catchPhrase":"User-centric fault-tolerant solution","bs":"revolutionize end-to-end systems"}},
  {"id":6,"name":"Mrs. Dennis Schulist","username":"Leopoldo_Corkery","email":"Karley_Dach@jasper.info","address":{"street":"Norberto Crossing","suite":"Apt. 950","city":"South Christy","zipcode":"23505-1337","geo":{"lat":"-71.4197","lng":"71.7478"}},"phone":"1-477-935-8478 x6430","website":"ola.org","company":{"name":"Considine-Lockman","catchPhrase":"Synchronised bottom-line interface","bs":"e-enable innovative applications"}},
  {"id":7,"name":"Kurtis Weissnat","username":"Elwyn.Skiles","email":"Telly.Hoeger@billy.biz","address":{"street":"Rex Trail","suite":"Suite 280","city":"Howemouth","zipcode":"58804-1099","geo":{"lat":"24.8918","lng":"21.8984"}},"phone":"210.067.6132","website":"elvis.io","company":{"name":"Johns Group","catchPhrase":"Configurable multimedia task-force","bs":"generate enterprise e-tailers"}},
  {"id":8,"name":"Nicholas Runolfsdottir V","username":"Maxime_Nienow","email":"Sherwood@rosamond.me","address":{"street":"Ellsworth Summit","suite":"Suite 729","city":"Aliyaview","zipcode":"45169","geo":{"lat":"-14.3990","lng":"-120.7677"}},"phone":"586.493.6943 x140","website":"jacynthe.com","company":{"name":"Abernathy Group","catchPhrase":"Implemented secondary concept","bs":"e-enable extensible e-tailers"}},
  {"id":9,"name":"Glenna Reichert","username":"Delphine","email":"Chaim_McDermott@dana.io","address":{"street":"Dayna Park","suite":"Suite 449","city":"Bartholomebury","zipcode":"76495-3109","geo":{"lat":"24.6463","lng":"-168.8889"}},"phone":"(775)976-6794 x41206","website":"conrad.com","company":{"name":"Yost and Sons","catchPhrase":"Switchable contextually-based project","bs":"aggregate real-time technologies"}},
  {"id":10,"name":"Clementina DuBuque","username":"Moriah.Stanton","email":"Rey.Padberg@karina.biz","address":{"street":"Kattie Turnpike","suite":"Suite 198","city":"Lebsackbury","zipcode":"31428-2261","geo":{"lat":"-38.2386","lng":"57.2232"}},"phone":"024-648-3804","website":"ambrose.net","company":{"name":"Hoeger LLC","catchPhrase":"Centralized empowering task-force","bs":"target end-to-end models"}}
]

def fetch_users(url: str) -> list:
    print(f"[1] Fetching data from: {url}")
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(f"    ✓ Retrieved {len(data)} user records from live API.")
        return data
    except Exception as e:
        print(f"    ⚠  Live API unreachable ({e}). Using embedded dataset.")
        print(f"    ✓ Loaded {len(FALLBACK_DATA)} user records.")
        return FALLBACK_DATA


# ─────────────────────────────────────────────
# STEP 2 — Save raw JSON
# ─────────────────────────────────────────────

def save_json(data: list, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"[2] JSON saved → {path}")


# ─────────────────────────────────────────────
# STEP 3 — Convert JSON → XML
# ─────────────────────────────────────────────

def json_to_xml(data: list, path: str) -> None:
    root = etree.Element("users")

    for user in data:
        user_el = etree.SubElement(root, "user")

        etree.SubElement(user_el, "id").text       = str(user.get("id", ""))
        etree.SubElement(user_el, "name").text     = user.get("name", "")
        etree.SubElement(user_el, "username").text = user.get("username", "")
        etree.SubElement(user_el, "email").text    = user.get("email", "")
        etree.SubElement(user_el, "phone").text    = user.get("phone", "")
        etree.SubElement(user_el, "website").text  = user.get("website", "")

        addr    = user.get("address", {})
        addr_el = etree.SubElement(user_el, "address")
        etree.SubElement(addr_el, "street").text  = addr.get("street", "")
        etree.SubElement(addr_el, "suite").text   = addr.get("suite", "")
        etree.SubElement(addr_el, "city").text    = addr.get("city", "")
        etree.SubElement(addr_el, "zipcode").text = addr.get("zipcode", "")

        geo    = addr.get("geo", {})
        geo_el = etree.SubElement(addr_el, "geo")
        etree.SubElement(geo_el, "lat").text = geo.get("lat", "")
        etree.SubElement(geo_el, "lng").text = geo.get("lng", "")

        comp    = user.get("company", {})
        comp_el = etree.SubElement(user_el, "company")
        etree.SubElement(comp_el, "companyName").text = comp.get("name", "")
        etree.SubElement(comp_el, "catchPhrase").text = comp.get("catchPhrase", "")
        etree.SubElement(comp_el, "bs").text          = comp.get("bs", "")

    tree = etree.ElementTree(root)
    tree.write(path, pretty_print=True, xml_declaration=True, encoding="UTF-8")
    print(f"[3] XML saved  → {path}")


# ─────────────────────────────────────────────
# STEP 4 — Apply XSLT → HTML
# ─────────────────────────────────────────────

def xml_to_html(xml_path: str, xslt_path: str, html_path: str) -> None:
    xml_doc   = etree.parse(xml_path)
    xslt_doc  = etree.parse(xslt_path)
    transform = etree.XSLT(xslt_doc)
    result    = transform(xml_doc)

    with open(html_path, "wb") as f:
        f.write(bytes(result))
    print(f"[4] HTML saved → {html_path}")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    API_URL   = "https://jsonplaceholder.typicode.com/users"
    JSON_FILE = "users.json"
    XML_FILE  = "users.xml"
    XSLT_FILE = "users.xslt"
    HTML_FILE = "users_report.html"

    users = fetch_users(API_URL)
    save_json(users, JSON_FILE)
    json_to_xml(users, XML_FILE)
    xml_to_html(XML_FILE, XSLT_FILE, HTML_FILE)

    print("\n✅ Pipeline complete! Open users_report.html in your browser.")
