"""
Comprehensive risk data for KYC/AML compliance screening.
Contains country risk ratings, adverse media entries, and occupation risk classifications.
"""

COUNTRY_RISK_DATABASE = {
    "AF": {
        "name": "Afghanistan",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 16,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Drug trafficking", "Weak AML controls", "Corruption", "Failed state"]
    },
    "AL": {
        "name": "Albania",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Organized crime", "Drug trafficking", "Corruption"]
    },
    "DZ": {
        "name": "Algeria",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 33,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls", "Terrorism financing"]
    },
    "AD": {
        "name": "Andorra",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 65,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Banking secrecy"]
    },
    "AO": {
        "name": "Angola",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 27,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Money laundering", "Weak AML controls"]
    },
    "AG": {
        "name": "Antigua and Barbuda",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 47,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Offshore banking"]
    },
    "AR": {
        "name": "Argentina",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 38,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Currency controls evasion", "Drug trafficking"]
    },
    "AM": {
        "name": "Armenia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 46,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime"]
    },
    "AU": {
        "name": "Australia",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 75,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "AT": {
        "name": "Austria",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 74,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "AZ": {
        "name": "Azerbaijan",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 23,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Authoritarianism", "Money laundering"]
    },
    "BS": {
        "name": "Bahamas",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 64,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Offshore banking", "Shell companies"]
    },
    "BH": {
        "name": "Bahrain",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 42,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Offshore banking"]
    },
    "BD": {
        "name": "Bangladesh",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 25,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Weak AML controls", "Trade-based money laundering"]
    },
    "BB": {
        "name": "Barbados",
        "risk_level": "LOW",
        "fatf_status": "GREY_LIST",
        "cpi_score": 65,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Offshore banking"]
    },
    "BY": {
        "name": "Belarus",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 39,
        "tax_haven": False,
        "high_risk_factors": ["Sanctions evasion", "Authoritarianism", "Corruption"]
    },
    "BE": {
        "name": "Belgium",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 73,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "BZ": {
        "name": "Belize",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 30,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Offshore banking", "Drug trafficking"]
    },
    "BJ": {
        "name": "Benin",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 43,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "BT": {
        "name": "Bhutan",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 68,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "BO": {
        "name": "Bolivia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 31,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Weak AML controls"]
    },
    "BA": {
        "name": "Bosnia and Herzegovina",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 34,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime", "Weak AML controls"]
    },
    "BW": {
        "name": "Botswana",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 55,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "BR": {
        "name": "Brazil",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 38,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime", "Drug trafficking", "Money laundering"]
    },
    "BN": {
        "name": "Brunei",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 60,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "BG": {
        "name": "Bulgaria",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 43,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime", "Money laundering"]
    },
    "BF": {
        "name": "Burkina Faso",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 42,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Weak AML controls", "Political instability"]
    },
    "BI": {
        "name": "Burundi",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 17,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Political instability", "Weak AML controls"]
    },
    "CV": {
        "name": "Cabo Verde",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 58,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "KH": {
        "name": "Cambodia",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 22,
        "tax_haven": False,
        "high_risk_factors": ["Money laundering", "Corruption", "Weak AML controls", "Casino money laundering"]
    },
    "CM": {
        "name": "Cameroon",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 26,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Weak AML controls"]
    },
    "CA": {
        "name": "Canada",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 74,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "CF": {
        "name": "Central African Republic",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 19,
        "tax_haven": False,
        "high_risk_factors": ["Political instability", "Weak AML controls", "Corruption", "Armed conflict"]
    },
    "TD": {
        "name": "Chad",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 20,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Political instability", "Terrorism financing"]
    },
    "CL": {
        "name": "Chile",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 67,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "CN": {
        "name": "China",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 45,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Capital flight", "Trade-based money laundering", "Intellectual property theft"]
    },
    "CO": {
        "name": "Colombia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 39,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Money laundering", "Terrorism financing"]
    },
    "KM": {
        "name": "Comoros",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 20,
        "tax_haven": False,
        "high_risk_factors": ["Weak AML controls", "Corruption"]
    },
    "CG": {
        "name": "Congo",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 21,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Money laundering", "Weak AML controls"]
    },
    "CD": {
        "name": "Democratic Republic of the Congo",
        "risk_level": "VERY_HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 20,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Armed conflict", "Money laundering", "Natural resource exploitation", "Weak AML controls"]
    },
    "CR": {
        "name": "Costa Rica",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 54,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "CI": {
        "name": "Cote d'Ivoire",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 37,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "HR": {
        "name": "Croatia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 50,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "CU": {
        "name": "Cuba",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 42,
        "tax_haven": False,
        "high_risk_factors": ["Sanctions", "Weak AML controls", "Limited transparency"]
    },
    "CY": {
        "name": "Cyprus",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 53,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Shell companies", "Money laundering"]
    },
    "CZ": {
        "name": "Czech Republic",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 56,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "DK": {
        "name": "Denmark",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 88,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "DJ": {
        "name": "Djibouti",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 30,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "DM": {
        "name": "Dominica",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 55,
        "tax_haven": True,
        "high_risk_factors": ["Citizenship by investment", "Offshore banking"]
    },
    "DO": {
        "name": "Dominican Republic",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 28,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Money laundering"]
    },
    "EC": {
        "name": "Ecuador",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption"]
    },
    "EG": {
        "name": "Egypt",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 30,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Weak AML controls"]
    },
    "SV": {
        "name": "El Salvador",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 33,
        "tax_haven": False,
        "high_risk_factors": ["Gang activity", "Corruption", "Money laundering"]
    },
    "GQ": {
        "name": "Equatorial Guinea",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 17,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Authoritarianism", "Money laundering", "Kleptocracy"]
    },
    "ER": {
        "name": "Eritrea",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 22,
        "tax_haven": False,
        "high_risk_factors": ["Sanctions", "Human trafficking", "Weak AML controls"]
    },
    "EE": {
        "name": "Estonia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 74,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "SZ": {
        "name": "Eswatini",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 32,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "ET": {
        "name": "Ethiopia",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 38,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Political instability", "Weak AML controls", "Armed conflict"]
    },
    "FJ": {
        "name": "Fiji",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 53,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "FI": {
        "name": "Finland",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 87,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "FR": {
        "name": "France",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 71,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "GA": {
        "name": "Gabon",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 29,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "GM": {
        "name": "Gambia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 34,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "GE": {
        "name": "Georgia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 56,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "DE": {
        "name": "Germany",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 79,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "GH": {
        "name": "Ghana",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 43,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "GR": {
        "name": "Greece",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 52,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "GD": {
        "name": "Grenada",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 53,
        "tax_haven": True,
        "high_risk_factors": ["Citizenship by investment"]
    },
    "GT": {
        "name": "Guatemala",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 24,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Gang activity"]
    },
    "GN": {
        "name": "Guinea",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 25,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Political instability", "Weak AML controls"]
    },
    "GW": {
        "name": "Guinea-Bissau",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 21,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Political instability", "Weak AML controls"]
    },
    "GY": {
        "name": "Guyana",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 40,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption"]
    },
    "HT": {
        "name": "Haiti",
        "risk_level": "VERY_HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 17,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Gang activity", "Weak AML controls", "Political instability"]
    },
    "HN": {
        "name": "Honduras",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 23,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Gang activity"]
    },
    "HU": {
        "name": "Hungary",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 42,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "IS": {
        "name": "Iceland",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 74,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "IN": {
        "name": "India",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 40,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Trade-based money laundering"]
    },
    "ID": {
        "name": "Indonesia",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 34,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Weak AML controls"]
    },
    "IR": {
        "name": "Iran",
        "risk_level": "VERY_HIGH",
        "fatf_status": "BLACK_LIST",
        "cpi_score": 24,
        "tax_haven": False,
        "high_risk_factors": ["Sanctions", "Terrorism financing", "WMD proliferation", "Weak AML controls", "Sanctions evasion"]
    },
    "IQ": {
        "name": "Iraq",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 23,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Corruption", "Weak AML controls", "Political instability"]
    },
    "IE": {
        "name": "Ireland",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 77,
        "tax_haven": True,
        "high_risk_factors": ["Corporate tax haven"]
    },
    "IL": {
        "name": "Israel",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 62,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "IT": {
        "name": "Italy",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 56,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "JM": {
        "name": "Jamaica",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 44,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Money laundering"]
    },
    "JP": {
        "name": "Japan",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 73,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "JO": {
        "name": "Jordan",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 47,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing"]
    },
    "KZ": {
        "name": "Kazakhstan",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Authoritarianism", "Money laundering"]
    },
    "KE": {
        "name": "Kenya",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 32,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Money laundering"]
    },
    "KI": {
        "name": "Kiribati",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 50,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "KP": {
        "name": "North Korea",
        "risk_level": "VERY_HIGH",
        "fatf_status": "BLACK_LIST",
        "cpi_score": 17,
        "tax_haven": False,
        "high_risk_factors": ["Sanctions", "WMD proliferation", "Counterfeiting", "Cyber crime", "Sanctions evasion"]
    },
    "KR": {
        "name": "South Korea",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 63,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "KW": {
        "name": "Kuwait",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 42,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Corruption"]
    },
    "KG": {
        "name": "Kyrgyzstan",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 27,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime", "Weak AML controls"]
    },
    "LA": {
        "name": "Laos",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 28,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Casino money laundering", "Weak AML controls"]
    },
    "LV": {
        "name": "Latvia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 59,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "LB": {
        "name": "Lebanon",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 24,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Corruption", "Banking secrecy", "Political instability", "Hezbollah financing"]
    },
    "LS": {
        "name": "Lesotho",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 37,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "LR": {
        "name": "Liberia",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 25,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls", "Drug trafficking"]
    },
    "LY": {
        "name": "Libya",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 17,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Political instability", "Corruption", "Armed conflict", "Human trafficking"]
    },
    "LI": {
        "name": "Liechtenstein",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 79,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Banking secrecy"]
    },
    "LT": {
        "name": "Lithuania",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 61,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "LU": {
        "name": "Luxembourg",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 77,
        "tax_haven": True,
        "high_risk_factors": ["Corporate tax haven"]
    },
    "MG": {
        "name": "Madagascar",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 26,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "MW": {
        "name": "Malawi",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 34,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "MY": {
        "name": "Malaysia",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 50,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Money laundering"]
    },
    "MV": {
        "name": "Maldives",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 39,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Money laundering"]
    },
    "ML": {
        "name": "Mali",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 28,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Drug trafficking", "Political instability", "Weak AML controls"]
    },
    "MT": {
        "name": "Malta",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 51,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Citizenship by investment", "Money laundering"]
    },
    "MH": {
        "name": "Marshall Islands",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 45,
        "tax_haven": True,
        "high_risk_factors": ["Shell companies", "Flag of convenience"]
    },
    "MR": {
        "name": "Mauritania",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 28,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Weak AML controls"]
    },
    "MU": {
        "name": "Mauritius",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 50,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Offshore financial center"]
    },
    "MX": {
        "name": "Mexico",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 31,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Money laundering", "Organized crime"]
    },
    "FM": {
        "name": "Micronesia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 45,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "MD": {
        "name": "Moldova",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Money laundering", "Organized crime"]
    },
    "MC": {
        "name": "Monaco",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 71,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Wealth concealment"]
    },
    "MN": {
        "name": "Mongolia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 35,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "ME": {
        "name": "Montenegro",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 45,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime", "Citizenship by investment"]
    },
    "MA": {
        "name": "Morocco",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 38,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Terrorism financing"]
    },
    "MZ": {
        "name": "Mozambique",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 26,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Drug trafficking", "Weak AML controls"]
    },
    "MM": {
        "name": "Myanmar",
        "risk_level": "VERY_HIGH",
        "fatf_status": "BLACK_LIST",
        "cpi_score": 23,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Money laundering", "Human rights abuses", "Weak AML controls", "Political instability"]
    },
    "NA": {
        "name": "Namibia",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 49,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "NR": {
        "name": "Nauru",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 40,
        "tax_haven": True,
        "high_risk_factors": ["Offshore banking history", "Money laundering history"]
    },
    "NP": {
        "name": "Nepal",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 33,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "NL": {
        "name": "Netherlands",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 80,
        "tax_haven": True,
        "high_risk_factors": ["Corporate tax haven"]
    },
    "NZ": {
        "name": "New Zealand",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 87,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "NI": {
        "name": "Nicaragua",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 19,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Drug trafficking", "Authoritarianism", "Weak AML controls"]
    },
    "NE": {
        "name": "Niger",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 32,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Corruption", "Political instability"]
    },
    "NG": {
        "name": "Nigeria",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 24,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Fraud", "Money laundering", "Terrorism financing", "Oil theft"]
    },
    "MK": {
        "name": "North Macedonia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 40,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime"]
    },
    "NO": {
        "name": "Norway",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 84,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "OM": {
        "name": "Oman",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 52,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "PK": {
        "name": "Pakistan",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 27,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Corruption", "Weak AML controls", "Drug trafficking"]
    },
    "PW": {
        "name": "Palau",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 50,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "PA": {
        "name": "Panama",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 36,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Shell companies", "Money laundering", "Drug trafficking"]
    },
    "PG": {
        "name": "Papua New Guinea",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 28,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "PY": {
        "name": "Paraguay",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 28,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Contraband"]
    },
    "PE": {
        "name": "Peru",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Illegal mining"]
    },
    "PH": {
        "name": "Philippines",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 33,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Drug trafficking", "Casino money laundering", "Terrorism financing"]
    },
    "PL": {
        "name": "Poland",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 55,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "PT": {
        "name": "Portugal",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 62,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "QA": {
        "name": "Qatar",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 58,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing"]
    },
    "RO": {
        "name": "Romania",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 46,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime"]
    },
    "RU": {
        "name": "Russia",
        "risk_level": "HIGH",
        "fatf_status": "MEMBER",
        "cpi_score": 28,
        "tax_haven": False,
        "high_risk_factors": ["Sanctions", "Corruption", "Money laundering", "Oligarch networks", "Sanctions evasion"]
    },
    "RW": {
        "name": "Rwanda",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 53,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "KN": {
        "name": "Saint Kitts and Nevis",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 52,
        "tax_haven": True,
        "high_risk_factors": ["Citizenship by investment", "Tax haven"]
    },
    "LC": {
        "name": "Saint Lucia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 55,
        "tax_haven": True,
        "high_risk_factors": ["Citizenship by investment"]
    },
    "VC": {
        "name": "Saint Vincent and the Grenadines",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 50,
        "tax_haven": True,
        "high_risk_factors": ["Offshore banking", "Shell companies"]
    },
    "WS": {
        "name": "Samoa",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 50,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven"]
    },
    "SM": {
        "name": "San Marino",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 63,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven"]
    },
    "ST": {
        "name": "Sao Tome and Principe",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 45,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "SA": {
        "name": "Saudi Arabia",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 53,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Human rights concerns"]
    },
    "SN": {
        "name": "Senegal",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 43,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "RS": {
        "name": "Serbia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime"]
    },
    "SC": {
        "name": "Seychelles",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 52,
        "tax_haven": True,
        "high_risk_factors": ["Offshore financial center", "Shell companies"]
    },
    "SL": {
        "name": "Sierra Leone",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 34,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls", "Diamond smuggling"]
    },
    "SG": {
        "name": "Singapore",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 83,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven"]
    },
    "SK": {
        "name": "Slovakia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 53,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "SI": {
        "name": "Slovenia",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 56,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "SB": {
        "name": "Solomon Islands",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 42,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "SO": {
        "name": "Somalia",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 12,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Piracy", "Failed state", "Weak AML controls", "Al-Shabaab"]
    },
    "ZA": {
        "name": "South Africa",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 43,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Money laundering", "Organized crime", "State capture"]
    },
    "SS": {
        "name": "South Sudan",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 13,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Armed conflict", "Weak AML controls", "Political instability", "Kleptocracy"]
    },
    "ES": {
        "name": "Spain",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 60,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "LK": {
        "name": "Sri Lanka",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "SD": {
        "name": "Sudan",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 16,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Armed conflict", "Sanctions", "Corruption", "Weak AML controls"]
    },
    "SR": {
        "name": "Suriname",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption"]
    },
    "SE": {
        "name": "Sweden",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 83,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "CH": {
        "name": "Switzerland",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 82,
        "tax_haven": True,
        "high_risk_factors": ["Banking secrecy"]
    },
    "SY": {
        "name": "Syria",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 13,
        "tax_haven": False,
        "high_risk_factors": ["Sanctions", "Terrorism financing", "Armed conflict", "Drug production", "Corruption"]
    },
    "TJ": {
        "name": "Tajikistan",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 20,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Drug trafficking", "Weak AML controls"]
    },
    "TZ": {
        "name": "Tanzania",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 38,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "TH": {
        "name": "Thailand",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 35,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Human trafficking", "Drug trafficking"]
    },
    "TL": {
        "name": "Timor-Leste",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 42,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "TG": {
        "name": "Togo",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 30,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "TO": {
        "name": "Tonga",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 48,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "TT": {
        "name": "Trinidad and Tobago",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 35,
        "tax_haven": False,
        "high_risk_factors": ["Drug trafficking", "Corruption", "Money laundering"]
    },
    "TN": {
        "name": "Tunisia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 40,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing"]
    },
    "TR": {
        "name": "Turkey",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Corruption", "Sanctions evasion", "Money laundering"]
    },
    "TM": {
        "name": "Turkmenistan",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 19,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Authoritarianism", "Weak AML controls", "Kleptocracy"]
    },
    "TV": {
        "name": "Tuvalu",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 48,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "UG": {
        "name": "Uganda",
        "risk_level": "HIGH",
        "fatf_status": "GREY_LIST",
        "cpi_score": 26,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Terrorism financing", "Weak AML controls"]
    },
    "UA": {
        "name": "Ukraine",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 33,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Armed conflict", "Oligarch networks", "Weak AML controls"]
    },
    "AE": {
        "name": "United Arab Emirates",
        "risk_level": "MEDIUM",
        "fatf_status": "MEMBER",
        "cpi_score": 67,
        "tax_haven": True,
        "high_risk_factors": ["Money laundering", "Sanctions evasion", "Gold smuggling"]
    },
    "GB": {
        "name": "United Kingdom",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 73,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "US": {
        "name": "United States",
        "risk_level": "LOW",
        "fatf_status": "MEMBER",
        "cpi_score": 69,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "UY": {
        "name": "Uruguay",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 74,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "UZ": {
        "name": "Uzbekistan",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 31,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Authoritarianism", "Weak AML controls"]
    },
    "VU": {
        "name": "Vanuatu",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 43,
        "tax_haven": True,
        "high_risk_factors": ["Tax haven", "Citizenship by investment", "Offshore banking"]
    },
    "VA": {
        "name": "Vatican City",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 65,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "VE": {
        "name": "Venezuela",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 14,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Drug trafficking", "Sanctions", "Money laundering", "Kleptocracy"]
    },
    "VN": {
        "name": "Vietnam",
        "risk_level": "MEDIUM",
        "fatf_status": "GREY_LIST",
        "cpi_score": 33,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls", "Money laundering"]
    },
    "YE": {
        "name": "Yemen",
        "risk_level": "VERY_HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 16,
        "tax_haven": False,
        "high_risk_factors": ["Terrorism financing", "Armed conflict", "Corruption", "Weak AML controls", "Humanitarian crisis"]
    },
    "ZM": {
        "name": "Zambia",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 33,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Weak AML controls"]
    },
    "ZW": {
        "name": "Zimbabwe",
        "risk_level": "HIGH",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 23,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Sanctions", "Money laundering", "Diamond smuggling"]
    },
    "TW": {
        "name": "Taiwan",
        "risk_level": "LOW",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 68,
        "tax_haven": False,
        "high_risk_factors": []
    },
    "XK": {
        "name": "Kosovo",
        "risk_level": "MEDIUM",
        "fatf_status": "NON_MEMBER",
        "cpi_score": 36,
        "tax_haven": False,
        "high_risk_factors": ["Corruption", "Organized crime", "Weak AML controls"]
    },
}


ADVERSE_MEDIA_DATABASE = [
    {
        "subject_name": "Viktor Petrov",
        "aliases": ["Viktor P.", "V. Petrov", "Viktor Andreyevich Petrov"],
        "headline": "Russian Businessman Charged in $2.3B Money Laundering Scheme Through London Properties",
        "source": "Financial Times",
        "date": "2024-03-15",
        "category": "MONEY_LAUNDERING",
        "severity": "CRITICAL",
        "summary": "Viktor Petrov, a Russian-born businessman with ties to Kremlin-linked oligarchs, has been charged by UK authorities for orchestrating a $2.3 billion money laundering operation through luxury London real estate. The scheme involved dozens of shell companies registered in the British Virgin Islands and Cyprus.",
        "countries": ["Russia", "United Kingdom", "Cyprus", "British Virgin Islands"],
        "keywords": ["money laundering", "real estate", "shell companies", "oligarch", "sanctions"]
    },
    {
        "subject_name": "Chen Wei Holdings Ltd",
        "aliases": ["CW Holdings", "Chen Wei International", "CWH Group"],
        "headline": "Hong Kong Trading Firm Linked to North Korean Sanctions Evasion Network",
        "source": "Reuters",
        "date": "2023-11-22",
        "category": "SANCTIONS_EVASION",
        "severity": "CRITICAL",
        "summary": "UN investigators have identified Chen Wei Holdings as a key node in a network of front companies facilitating banned exports to North Korea. The firm allegedly shipped dual-use technology and luxury goods through intermediaries in Southeast Asia, violating multiple UN Security Council resolutions.",
        "countries": ["China", "North Korea", "Singapore", "Malaysia"],
        "keywords": ["sanctions evasion", "North Korea", "dual-use technology", "front companies", "UN violations"]
    },
    {
        "subject_name": "Maria Esperanza Gutierrez",
        "aliases": ["M. Gutierrez", "La Esperanza"],
        "headline": "Former Venezuelan Oil Minister Arrested in Spain for Embezzlement and Bribery",
        "source": "Bloomberg",
        "date": "2024-01-08",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Maria Esperanza Gutierrez, Venezuela's former petroleum minister, was arrested at her Madrid residence on charges of embezzling $850 million from the state oil company PDVSA. Investigators traced funds through accounts in Panama, Switzerland, and Andorra.",
        "countries": ["Venezuela", "Spain", "Panama", "Switzerland"],
        "keywords": ["corruption", "embezzlement", "PDVSA", "government official", "bribery"]
    },
    {
        "subject_name": "Ahmed Hassan Al-Rashid",
        "aliases": ["A. Al-Rashid", "Ahmed Al-Rashid"],
        "headline": "UAE-Based Businessman Sanctioned for Financing Terrorist Networks in East Africa",
        "source": "Wall Street Journal",
        "date": "2023-09-14",
        "category": "TERRORISM",
        "severity": "CRITICAL",
        "summary": "The US Treasury has designated Ahmed Hassan Al-Rashid for providing material support to Al-Shabaab through a network of hawaladars and front businesses across the UAE, Kenya, and Somalia. His assets totaling $45 million have been frozen across multiple jurisdictions.",
        "countries": ["United Arab Emirates", "Kenya", "Somalia"],
        "keywords": ["terrorism financing", "Al-Shabaab", "hawala", "sanctions designation", "Treasury"]
    },
    {
        "subject_name": "Northstar Capital Partners",
        "aliases": ["Northstar CP", "NStar Capital", "Northstar Group"],
        "headline": "Cayman Islands Fund Charged in $4.1B Ponzi Scheme Targeting Pension Funds",
        "source": "Financial Times",
        "date": "2024-05-20",
        "category": "FRAUD",
        "severity": "CRITICAL",
        "summary": "Northstar Capital Partners, a Cayman Islands-registered hedge fund, has been charged by the SEC with running a $4.1 billion Ponzi scheme. The fund allegedly fabricated returns and diverted pension fund investments into personal accounts of its directors in multiple offshore jurisdictions.",
        "countries": ["Cayman Islands", "United States", "Bahamas", "Luxembourg"],
        "keywords": ["Ponzi scheme", "hedge fund fraud", "pension funds", "SEC", "offshore"]
    },
    {
        "subject_name": "Giovanni Moretti",
        "aliases": ["G. Moretti", "Gio Moretti"],
        "headline": "Italian Construction Magnate Convicted of Bribing Government Officials for EU Contracts",
        "source": "BBC News",
        "date": "2023-07-30",
        "category": "BRIBERY",
        "severity": "HIGH",
        "summary": "Giovanni Moretti, CEO of Moretti Costruzioni SpA, was convicted of paying over EUR 12 million in bribes to Italian and EU officials to secure public infrastructure contracts worth EUR 3.2 billion. The scheme operated for over a decade across Italy, Romania, and Bulgaria.",
        "countries": ["Italy", "Romania", "Bulgaria"],
        "keywords": ["bribery", "construction", "government contracts", "EU fraud", "corruption"]
    },
    {
        "subject_name": "Precious Metals Exchange Corp",
        "aliases": ["PME Corp", "PM Exchange", "PMEC"],
        "headline": "Gold Trading Company Used as Front for Drug Cartel Money Laundering",
        "source": "Reuters",
        "date": "2024-02-12",
        "category": "MONEY_LAUNDERING",
        "severity": "CRITICAL",
        "summary": "US and Colombian authorities have dismantled a gold-based money laundering operation run through Precious Metals Exchange Corp. The company processed over $800 million in drug proceeds from Colombian and Mexican cartels through fraudulent gold transactions across Miami, Bogota, and Panama City.",
        "countries": ["United States", "Colombia", "Mexico", "Panama"],
        "keywords": ["money laundering", "gold trading", "drug cartel", "trade-based laundering", "precious metals"]
    },
    {
        "subject_name": "Oleg Kovalenko",
        "aliases": ["O. Kovalenko", "Oleg K."],
        "headline": "Ukrainian Oligarch's London Assets Frozen in Corruption Probe",
        "source": "The Guardian",
        "date": "2023-04-18",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "British courts have frozen approximately GBP 200 million in London assets belonging to Ukrainian oligarch Oleg Kovalenko. The National Crime Agency alleges the assets were acquired through corruption during the privatization of Ukrainian state assets in the early 2000s.",
        "countries": ["Ukraine", "United Kingdom"],
        "keywords": ["oligarch", "asset freeze", "corruption", "privatization", "unexplained wealth"]
    },
    {
        "subject_name": "Fatima Al-Zahrani",
        "aliases": ["F. Al-Zahrani", "Fatima Z."],
        "headline": "Saudi National Convicted of Running International Tax Evasion Network",
        "source": "Wall Street Journal",
        "date": "2024-04-03",
        "category": "TAX_EVASION",
        "severity": "HIGH",
        "summary": "Fatima Al-Zahrani has been convicted in a Swiss court for operating an international tax evasion network that helped wealthy Middle Eastern clients hide over $3.5 billion from tax authorities. The network utilized trusts and foundations across Switzerland, Liechtenstein, and the Channel Islands.",
        "countries": ["Saudi Arabia", "Switzerland", "Liechtenstein"],
        "keywords": ["tax evasion", "offshore trusts", "Swiss banking", "wealth concealment", "foundations"]
    },
    {
        "subject_name": "Dragon Gate Trading Co",
        "aliases": ["Dragon Gate", "DG Trading", "Dragon Gate International"],
        "headline": "Myanmar Shell Company Network Exposed in Jade and Timber Smuggling Operation",
        "source": "Bloomberg",
        "date": "2023-12-05",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "An international investigation has exposed Dragon Gate Trading as the hub of a network smuggling jade and illegally harvested timber from Myanmar. The operation generated over $500 million in illicit proceeds laundered through banks in Singapore and Hong Kong, with links to Myanmar military officials.",
        "countries": ["Myanmar", "Singapore", "China"],
        "keywords": ["smuggling", "jade", "timber", "military junta", "natural resources"]
    },
    {
        "subject_name": "Ricardo Fuentes Alarcon",
        "aliases": ["R. Fuentes", "El Arquitecto"],
        "headline": "Mexican Real Estate Developer Arrested for Laundering Cartel Profits Through Luxury Condos",
        "source": "Reuters",
        "date": "2024-06-01",
        "category": "MONEY_LAUNDERING",
        "severity": "CRITICAL",
        "summary": "Ricardo Fuentes Alarcon, a prominent Cancun real estate developer, was arrested for laundering approximately $1.2 billion for the Sinaloa cartel through luxury condominium developments. Properties in Mexico, Miami, and the Dominican Republic were used to integrate drug proceeds into the legitimate economy.",
        "countries": ["Mexico", "United States", "Dominican Republic"],
        "keywords": ["real estate laundering", "drug cartel", "luxury properties", "Sinaloa", "construction"]
    },
    {
        "subject_name": "Kwame Asante-Mensah",
        "aliases": ["K. Asante", "Kwame A.M."],
        "headline": "Ghanaian Politician Linked to Illegal Gold Mining and Environmental Destruction",
        "source": "BBC News",
        "date": "2023-08-25",
        "category": "ENVIRONMENTAL",
        "severity": "HIGH",
        "summary": "Ghanaian parliamentarian Kwame Asante-Mensah has been implicated in a massive illegal gold mining operation that has devastated river systems and forests across three regions. The operation, allegedly protected by his political influence, generated an estimated $200 million while causing severe mercury contamination.",
        "countries": ["Ghana"],
        "keywords": ["illegal mining", "environmental crime", "corruption", "galamsey", "mercury contamination"]
    },
    {
        "subject_name": "Sergei Volkov",
        "aliases": ["S. Volkov", "Sergei V."],
        "headline": "Former Russian Intelligence Officer Named in Cryptocurrency Laundering Operation",
        "source": "Financial Times",
        "date": "2024-07-14",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "Sergei Volkov, a former FSB officer, has been identified as the mastermind behind a cryptocurrency mixing service that processed over $700 million in ransomware proceeds. The service operated through servers in Russia and was used by multiple cybercrime groups to obscure stolen funds.",
        "countries": ["Russia", "Estonia", "Czech Republic"],
        "keywords": ["cryptocurrency", "ransomware", "cybercrime", "money laundering", "mixing service"]
    },
    {
        "subject_name": "Pacific Rim Logistics Ltd",
        "aliases": ["PRL", "Pacific Rim Group", "PR Logistics"],
        "headline": "Shipping Company Charged with Systematic Human Trafficking Across Southeast Asia",
        "source": "The Guardian",
        "date": "2023-06-10",
        "category": "HUMAN_TRAFFICKING",
        "severity": "CRITICAL",
        "summary": "Pacific Rim Logistics has been charged with trafficking over 3,000 migrant workers from Myanmar, Cambodia, and Laos into forced labor on fishing vessels and in factories across Thailand and Malaysia. Company executives allegedly generated $180 million from the exploitation scheme over five years.",
        "countries": ["Thailand", "Myanmar", "Cambodia", "Malaysia", "Laos"],
        "keywords": ["human trafficking", "forced labor", "fishing industry", "migrant workers", "exploitation"]
    },
    {
        "subject_name": "Hassan Ibrahim Osman",
        "aliases": ["H. Ibrahim", "Hassan O."],
        "headline": "Somali-British Businessman Charged with Financing Al-Shabaab Through Remittance Network",
        "source": "Reuters",
        "date": "2024-08-22",
        "category": "TERRORISM",
        "severity": "CRITICAL",
        "summary": "Hassan Ibrahim Osman, operating from London, has been charged with diverting funds from a legitimate remittance business to finance Al-Shabaab operations in Somalia and Kenya. Authorities estimate over $12 million was channeled to the terrorist group over three years through a complex layering system.",
        "countries": ["United Kingdom", "Somalia", "Kenya"],
        "keywords": ["terrorism financing", "remittance", "Al-Shabaab", "hawala", "money transfer"]
    },
    {
        "subject_name": "Isabelle Fontaine-Duval",
        "aliases": ["I. Fontaine", "Isabelle F.D."],
        "headline": "French Banker Convicted of Helping Clients Evade Taxes Through Luxembourg Structures",
        "source": "Le Monde",
        "date": "2023-10-30",
        "category": "TAX_EVASION",
        "severity": "MEDIUM",
        "summary": "Isabelle Fontaine-Duval, a former senior private banker at a major French bank, has been convicted of helping over 200 high-net-worth clients evade French taxes through Luxembourg holding structures. The total tax evaded is estimated at EUR 450 million over a decade.",
        "countries": ["France", "Luxembourg"],
        "keywords": ["tax evasion", "private banking", "Luxembourg", "holding companies", "wealthy clients"]
    },
    {
        "subject_name": "Mohammed Al-Qassim",
        "aliases": ["M. Al-Qassim", "Abu Qassim"],
        "headline": "Kuwaiti National Designated for Financing ISIS Cells in Iraq and Syria",
        "source": "Wall Street Journal",
        "date": "2023-03-08",
        "category": "TERRORISM",
        "severity": "CRITICAL",
        "summary": "The US Treasury and Kuwaiti authorities have jointly designated Mohammed Al-Qassim for providing financial support to ISIS cells operating in Iraq and Syria. He allegedly used a network of charitable organizations and currency exchanges to funnel approximately $28 million to the terrorist group.",
        "countries": ["Kuwait", "Iraq", "Syria"],
        "keywords": ["ISIS financing", "terrorism", "charity fraud", "currency exchange", "designation"]
    },
    {
        "subject_name": "Andrei Babescu",
        "aliases": ["A. Babescu", "Andrei B."],
        "headline": "Romanian Crime Boss Convicted in EUR 500M VAT Fraud Spanning Five EU Countries",
        "source": "Europol Press Release",
        "date": "2024-02-28",
        "category": "FRAUD",
        "severity": "HIGH",
        "summary": "Andrei Babescu has been convicted as the leader of a criminal network that defrauded EU member states of over EUR 500 million through carousel VAT fraud schemes. The operation involved hundreds of shell companies across Romania, Hungary, Germany, Austria, and Italy.",
        "countries": ["Romania", "Hungary", "Germany", "Austria", "Italy"],
        "keywords": ["VAT fraud", "carousel fraud", "organized crime", "shell companies", "EU"]
    },
    {
        "subject_name": "Syed Mansoor Khan",
        "aliases": ["S.M. Khan", "Mansoor Khan"],
        "headline": "Pakistani Cryptocurrency Exchange Operator Arrested for $340M Investor Fraud",
        "source": "Bloomberg",
        "date": "2024-09-05",
        "category": "FRAUD",
        "severity": "HIGH",
        "summary": "Syed Mansoor Khan, operator of a Pakistani cryptocurrency exchange, was arrested in Dubai after fleeing Pakistan when his platform collapsed. Over 25,000 investors lost approximately $340 million in what investigators describe as a classic Ponzi scheme dressed in cryptocurrency terminology.",
        "countries": ["Pakistan", "United Arab Emirates"],
        "keywords": ["cryptocurrency fraud", "Ponzi scheme", "investor fraud", "exchange collapse", "Dubai"]
    },
    {
        "subject_name": "Elena Sorokina",
        "aliases": ["E. Sorokina", "Elena S."],
        "headline": "Russian Art Dealer Investigated for Laundering Sanctioned Oligarch Money Through Art Sales",
        "source": "Financial Times",
        "date": "2024-03-28",
        "category": "SANCTIONS_EVASION",
        "severity": "HIGH",
        "summary": "Elena Sorokina, a prominent London and New York art dealer, is under investigation for facilitating the sale of high-value artworks on behalf of sanctioned Russian oligarchs. The scheme allegedly allowed oligarchs to convert frozen assets into liquid funds through private art transactions worth over $150 million.",
        "countries": ["Russia", "United Kingdom", "United States"],
        "keywords": ["art market", "sanctions evasion", "oligarch", "money laundering", "luxury assets"]
    },
    {
        "subject_name": "Jorge Enrique Castillo",
        "aliases": ["J. Castillo", "Jorge E.C."],
        "headline": "Colombian Senator Arrested in DEA Operation for Cocaine Trafficking Protection",
        "source": "Reuters",
        "date": "2023-05-16",
        "category": "CORRUPTION",
        "severity": "CRITICAL",
        "summary": "Colombian Senator Jorge Enrique Castillo has been arrested in a joint DEA-Colombian police operation for providing political protection to cocaine trafficking operations. He allegedly received over $50 million in bribes over eight years to protect drug routes and block anti-narcotics legislation.",
        "countries": ["Colombia", "United States"],
        "keywords": ["corruption", "drug trafficking", "politician", "DEA", "protection racket"]
    },
    {
        "subject_name": "Apex Financial Services",
        "aliases": ["Apex FS", "Apex Group", "AFS International"],
        "headline": "Dubai-Based Financial Firm Suspended for Processing Iran Sanctions-Busting Transactions",
        "source": "Wall Street Journal",
        "date": "2024-01-20",
        "category": "SANCTIONS_EVASION",
        "severity": "CRITICAL",
        "summary": "Apex Financial Services, a Dubai-based money service business, has been suspended by UAE regulators for processing approximately $2.1 billion in transactions linked to Iranian sanctions evasion. The firm allegedly used front companies in Turkey and Iraq to disguise the origin and destination of funds.",
        "countries": ["United Arab Emirates", "Iran", "Turkey", "Iraq"],
        "keywords": ["sanctions evasion", "Iran", "money service business", "front companies", "UAE"]
    },
    {
        "subject_name": "Nikolai Chernyshev",
        "aliases": ["N. Chernyshev", "Nikolai C."],
        "headline": "Belarusian Arms Dealer Indicted for Weapons Trafficking to Conflict Zones",
        "source": "BBC News",
        "date": "2023-12-18",
        "category": "SANCTIONS_EVASION",
        "severity": "CRITICAL",
        "summary": "Nikolai Chernyshev, a Belarusian national operating from Dubai, has been indicted by US authorities for trafficking weapons to conflict zones in Africa and the Middle East in violation of international arms embargoes. The operation moved over $400 million in military equipment through a network of freight companies.",
        "countries": ["Belarus", "United Arab Emirates", "Libya", "Sudan"],
        "keywords": ["arms trafficking", "weapons", "embargo violation", "conflict zones", "freight"]
    },
    {
        "subject_name": "Priya Deepak Sharma",
        "aliases": ["P. Sharma", "Priya D. Sharma"],
        "headline": "Indian Diamond Merchant Family Accused of $1.8B Bank Fraud and Money Laundering",
        "source": "Bloomberg",
        "date": "2024-04-15",
        "category": "FINANCIAL_CRIME",
        "severity": "CRITICAL",
        "summary": "The Sharma family, prominent diamond merchants in Mumbai, stand accused of defrauding Indian public sector banks of approximately $1.8 billion through fraudulent letters of undertaking. The proceeds were laundered through diamond trading companies in Antwerp, Dubai, and Hong Kong before being invested in global real estate.",
        "countries": ["India", "Belgium", "United Arab Emirates", "Hong Kong"],
        "keywords": ["bank fraud", "diamond trade", "letters of undertaking", "money laundering", "real estate"]
    },
    {
        "subject_name": "Thomas van der Berg",
        "aliases": ["T. van der Berg", "Thomas V."],
        "headline": "Dutch Cryptocurrency Mogul Arrested for Operating Dark Web Marketplace",
        "source": "Europol Press Release",
        "date": "2023-09-28",
        "category": "FINANCIAL_CRIME",
        "severity": "HIGH",
        "summary": "Thomas van der Berg has been arrested by Dutch authorities for operating one of the largest dark web marketplaces facilitating drug sales, stolen data trading, and money laundering services. The platform processed over EUR 300 million in cryptocurrency transactions annually.",
        "countries": ["Netherlands", "Germany", "United States"],
        "keywords": ["dark web", "cryptocurrency", "drug marketplace", "cybercrime", "money laundering"]
    },
    {
        "subject_name": "Abdulrahman Yusuf Mohammed",
        "aliases": ["A. Mohammed", "Abu Yusuf"],
        "headline": "Nigerian Oil Executive Charged with $600M Crude Oil Theft and Corruption",
        "source": "Reuters",
        "date": "2024-05-08",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Abdulrahman Yusuf Mohammed, a former senior executive at a Nigerian state oil company, has been charged with orchestrating the theft of crude oil worth over $600 million. The stolen oil was reportedly sold on black markets and proceeds laundered through real estate investments in Dubai and London.",
        "countries": ["Nigeria", "United Arab Emirates", "United Kingdom"],
        "keywords": ["oil theft", "corruption", "state enterprise", "Nigeria", "real estate laundering"]
    },
    {
        "subject_name": "Li Jianming",
        "aliases": ["J. Li", "Li J.M."],
        "headline": "Chinese Fugitive Billionaire Sought by Interpol for Bank Fraud and Capital Flight",
        "source": "South China Morning Post",
        "date": "2023-08-12",
        "category": "FINANCIAL_CRIME",
        "severity": "HIGH",
        "summary": "Li Jianming, formerly one of China's wealthiest real estate developers, is the subject of an Interpol Red Notice after fleeing corruption charges. He allegedly orchestrated a $4.2 billion bank fraud and illegally moved capital abroad through underground banking channels to acquire properties in Vancouver, Sydney, and London.",
        "countries": ["China", "Canada", "Australia", "United Kingdom"],
        "keywords": ["capital flight", "bank fraud", "real estate", "Interpol", "underground banking"]
    },
    {
        "subject_name": "Global Harvest Trading LLC",
        "aliases": ["GHT", "Global Harvest", "GH Trading"],
        "headline": "Agricultural Commodities Firm Exposed as Sanctions Evasion Front for Syrian Regime",
        "source": "Financial Times",
        "date": "2024-06-18",
        "category": "SANCTIONS_EVASION",
        "severity": "HIGH",
        "summary": "Global Harvest Trading, registered in Lebanon, has been exposed as a front company used to circumvent Western sanctions on the Syrian regime. The firm facilitated oil and grain trades worth over $800 million, funneling proceeds to regime-connected businesses and individuals through Lebanese and Iraqi intermediaries.",
        "countries": ["Lebanon", "Syria", "Iraq"],
        "keywords": ["sanctions evasion", "Syria", "commodities", "front company", "oil trade"]
    },
    {
        "subject_name": "Aleksander Wojciechowski",
        "aliases": ["A. Wojciechowski", "Alek W."],
        "headline": "Polish Businessman Convicted in Multi-Country Cigarette Smuggling and Tax Fraud Ring",
        "source": "Europol Press Release",
        "date": "2023-11-05",
        "category": "TAX_EVASION",
        "severity": "MEDIUM",
        "summary": "Aleksander Wojciechowski has been convicted as the organizer of a massive cigarette smuggling ring that defrauded EU tax authorities of over EUR 200 million. The operation manufactured counterfeit cigarettes in Poland and distributed them across Western Europe through a sophisticated logistics network.",
        "countries": ["Poland", "Germany", "France", "United Kingdom"],
        "keywords": ["cigarette smuggling", "tax fraud", "counterfeiting", "organized crime", "customs"]
    },
    {
        "subject_name": "Dinesh Rajaratnam",
        "aliases": ["D. Rajaratnam", "Dinesh R."],
        "headline": "Sri Lankan Businessman Arrested for Financing Tamil Diaspora Extremist Activities",
        "source": "Reuters",
        "date": "2024-03-05",
        "category": "TERRORISM",
        "severity": "HIGH",
        "summary": "Dinesh Rajaratnam, a Sri Lankan-Canadian businessman, has been arrested in Toronto for channeling funds to Tamil extremist groups. Over a period of six years, he allegedly raised and transferred approximately $15 million through a network of front charities and businesses to support paramilitary activities.",
        "countries": ["Sri Lanka", "Canada"],
        "keywords": ["terrorism financing", "extremism", "diaspora", "charity fraud", "paramilitary"]
    },
    {
        "subject_name": "Moussa Diallo",
        "aliases": ["M. Diallo", "Moussa D."],
        "headline": "West African Gold Smuggler Sentenced for Environmental Devastation and Money Laundering",
        "source": "BBC News",
        "date": "2023-10-14",
        "category": "ENVIRONMENTAL",
        "severity": "HIGH",
        "summary": "Moussa Diallo, a Malian gold smuggler, has been sentenced to 15 years for operating illegal mining operations that devastated protected forest areas across Mali, Guinea, and Senegal. The operation laundered approximately $120 million through Dubai-based gold refineries and reinvested in European real estate.",
        "countries": ["Mali", "Guinea", "Senegal", "United Arab Emirates"],
        "keywords": ["gold smuggling", "environmental crime", "illegal mining", "deforestation", "money laundering"]
    },
    {
        "subject_name": "TransGlobal Shipping Inc",
        "aliases": ["TransGlobal", "TGS Inc", "TG Shipping"],
        "headline": "Panamanian Shipping Company Charged with Systematic Toxic Waste Dumping in West Africa",
        "source": "The Guardian",
        "date": "2024-07-01",
        "category": "ENVIRONMENTAL",
        "severity": "HIGH",
        "summary": "TransGlobal Shipping Inc has been charged with illegally dumping thousands of tons of toxic waste in coastal areas of Nigeria, Ghana, and Ivory Coast over a seven-year period. The company allegedly earned $90 million by accepting hazardous materials from European manufacturers and dumping them in unregulated sites.",
        "countries": ["Panama", "Nigeria", "Ghana", "Ivory Coast"],
        "keywords": ["toxic waste", "illegal dumping", "environmental crime", "shipping", "West Africa"]
    },
    {
        "subject_name": "Yuki Tanaka",
        "aliases": ["Y. Tanaka"],
        "headline": "Japanese Yakuza-Linked Executive Arrested in Casino Money Laundering Investigation",
        "source": "Nikkei Asia",
        "date": "2023-07-22",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "Yuki Tanaka, CEO of a Tokyo-based entertainment company, has been arrested for laundering Yakuza proceeds through casinos in Macau and the Philippines. Investigators estimate over $250 million was cleaned through high-stakes gambling operations and converted into legitimate business investments over four years.",
        "countries": ["Japan", "China", "Philippines"],
        "keywords": ["Yakuza", "casino laundering", "organized crime", "gambling", "Macau"]
    },
    {
        "subject_name": "Robert James Whitfield",
        "aliases": ["R. Whitfield", "Bob Whitfield"],
        "headline": "Former US Hedge Fund Manager Convicted in Insider Trading and Market Manipulation Scheme",
        "source": "Wall Street Journal",
        "date": "2024-08-10",
        "category": "FINANCIAL_CRIME",
        "severity": "HIGH",
        "summary": "Robert James Whitfield, former managing director of a New York hedge fund, has been convicted of insider trading and market manipulation generating over $180 million in illegal profits. The scheme involved obtaining material non-public information from corporate insiders across multiple industries.",
        "countries": ["United States"],
        "keywords": ["insider trading", "market manipulation", "hedge fund", "SEC violation", "securities fraud"]
    },
    {
        "subject_name": "Khalid bin Sultan Al-Maktoum",
        "aliases": ["K. Al-Maktoum", "Khalid Sultan"],
        "headline": "Emirati Royal Family Member Under Investigation for Art-Based Money Laundering",
        "source": "Bloomberg",
        "date": "2023-06-28",
        "category": "MONEY_LAUNDERING",
        "severity": "MEDIUM",
        "summary": "A member of a prominent Emirati royal family is under investigation by Swiss and US authorities for using high-value art purchases to launder funds of unclear origin. Transactions totaling over $400 million in art acquisitions across New York, London, and Geneva auction houses are being scrutinized.",
        "countries": ["United Arab Emirates", "Switzerland", "United States", "United Kingdom"],
        "keywords": ["art laundering", "auction houses", "royal family", "luxury assets", "wealth origin"]
    },
    {
        "subject_name": "Luisa Maria Fernandez-Vega",
        "aliases": ["L. Fernandez", "Luisa F.V."],
        "headline": "Honduran First Lady's Sister Charged with Diverting International Aid Funds",
        "source": "Reuters",
        "date": "2024-02-05",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Luisa Maria Fernandez-Vega has been charged with diverting over $45 million in international development aid intended for poverty reduction programs. The funds were allegedly channeled through NGOs she controlled into personal accounts in Guatemala, Miami, and the Cayman Islands.",
        "countries": ["Honduras", "Guatemala", "United States", "Cayman Islands"],
        "keywords": ["aid diversion", "corruption", "NGO fraud", "development funds", "politically exposed"]
    },
    {
        "subject_name": "Dmitri Sokolov",
        "aliases": ["D. Sokolov", "Dmitri S."],
        "headline": "Russian-Israeli Tech Billionaire Linked to Cyprus Golden Passport Fraud Scheme",
        "source": "Financial Times",
        "date": "2023-04-09",
        "category": "FRAUD",
        "severity": "MEDIUM",
        "summary": "Dmitri Sokolov has been linked to a scheme where Cyprus golden passports were fraudulently obtained for individuals connected to organized crime. As an intermediary, he allegedly facilitated passport applications for at least 30 individuals with criminal backgrounds, receiving commissions totaling EUR 25 million.",
        "countries": ["Russia", "Israel", "Cyprus"],
        "keywords": ["golden passport", "citizenship fraud", "intermediary", "organized crime", "Cyprus"]
    },
    {
        "subject_name": "Augustine Nwosu",
        "aliases": ["A. Nwosu", "Augustine N."],
        "headline": "Nigerian Cybercrime Kingpin Extradited to US for Business Email Compromise Schemes",
        "source": "Bloomberg",
        "date": "2024-04-22",
        "category": "FRAUD",
        "severity": "HIGH",
        "summary": "Augustine Nwosu has been extradited from Ghana to the US for orchestrating business email compromise schemes that defrauded companies of over $100 million. His network of cyber criminals operated across Nigeria, Ghana, South Africa, and Malaysia, targeting corporate treasury departments worldwide.",
        "countries": ["Nigeria", "Ghana", "United States", "South Africa"],
        "keywords": ["BEC fraud", "cybercrime", "email compromise", "extradition", "corporate fraud"]
    },
    {
        "subject_name": "Marcus van Heerden",
        "aliases": ["M. van Heerden", "Marcus VH"],
        "headline": "South African Mining Executive Charged in Illegal Diamond Trafficking Operation",
        "source": "Reuters",
        "date": "2023-09-02",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "Marcus van Heerden, a South African mining executive, has been charged with running an illegal diamond trafficking operation from conflict zones in Central Africa. The scheme generated approximately $320 million over five years, with diamonds being sold through Antwerp and Dubai before proceeds were invested in South African properties.",
        "countries": ["South Africa", "Democratic Republic of the Congo", "Belgium", "United Arab Emirates"],
        "keywords": ["conflict diamonds", "smuggling", "mining", "money laundering", "Kimberley Process"]
    },
    {
        "subject_name": "Hector Gabriel Suarez",
        "aliases": ["H. Suarez", "Gabriel Suarez"],
        "headline": "Argentine Banker Arrested for Operating Underground Banking Network for Drug Traffickers",
        "source": "Bloomberg",
        "date": "2024-05-30",
        "category": "MONEY_LAUNDERING",
        "severity": "CRITICAL",
        "summary": "Hector Gabriel Suarez, a Buenos Aires private banker, has been arrested for operating an underground banking network that moved over $1.5 billion for South American drug trafficking organizations. The system used trade-based laundering through grain exports and cryptocurrency to move funds between Argentina, Brazil, and Paraguay.",
        "countries": ["Argentina", "Brazil", "Paraguay"],
        "keywords": ["underground banking", "drug trafficking", "trade-based laundering", "cryptocurrency", "grain exports"]
    },
    {
        "subject_name": "Nadia Khoury-Haddad",
        "aliases": ["N. Khoury", "Nadia K.H."],
        "headline": "Lebanese-Canadian Real Estate Developer Convicted of Hezbollah Financing",
        "source": "Wall Street Journal",
        "date": "2023-11-15",
        "category": "TERRORISM",
        "severity": "CRITICAL",
        "summary": "Nadia Khoury-Haddad has been convicted in a Canadian court of using her real estate development business to channel funds to Hezbollah. Over a decade, approximately $22 million in profits from Toronto and Montreal properties was funneled through Lebanese intermediaries to the designated terrorist organization.",
        "countries": ["Canada", "Lebanon"],
        "keywords": ["Hezbollah", "terrorism financing", "real estate", "designated organization", "Canada"]
    },
    {
        "subject_name": "Raj Malhotra",
        "aliases": ["R. Malhotra", "Raj M."],
        "headline": "Indian Pharmaceutical Tycoon Charged With International Bribery of Health Officials",
        "source": "Financial Times",
        "date": "2024-01-30",
        "category": "BRIBERY",
        "severity": "HIGH",
        "summary": "Raj Malhotra, founder of a major Indian pharmaceutical company, has been charged with paying over $75 million in bribes to health officials across 12 African countries to secure government drug supply contracts. The DOJ alleges the bribery scheme operated for over seven years through intermediary consulting firms.",
        "countries": ["India", "Nigeria", "Kenya", "South Africa", "Ghana"],
        "keywords": ["pharmaceutical bribery", "FCPA", "healthcare corruption", "Africa", "government contracts"]
    },
    {
        "subject_name": "Stefan Muller",
        "aliases": ["S. Muller", "Stefan M."],
        "headline": "Swiss Banker Convicted of Helping Venezuelan Officials Hide Stolen Public Funds",
        "source": "Reuters",
        "date": "2023-05-22",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Stefan Muller, a former relationship manager at a major Swiss bank, has been convicted of helping Venezuelan government officials hide over $800 million stolen from state coffers. The funds were layered through a complex structure of trusts, foundations, and nominee accounts across Switzerland, Panama, and Antigua.",
        "countries": ["Switzerland", "Venezuela", "Panama", "Antigua and Barbuda"],
        "keywords": ["Swiss banking", "corruption", "Venezuelan officials", "trusts", "nominee accounts"]
    },
    {
        "subject_name": "James O'Brien",
        "aliases": ["J. O'Brien", "Jimmy O."],
        "headline": "Irish Property Developer Linked to Paramilitray Money Laundering Through Construction",
        "source": "BBC News",
        "date": "2024-06-25",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "James O'Brien, a prominent Northern Irish property developer, is under investigation for laundering money linked to paramilitary organizations through his construction businesses. Police estimate over GBP 50 million in criminal proceeds was integrated into legitimate property developments in Belfast and Dublin over eight years.",
        "countries": ["United Kingdom", "Ireland"],
        "keywords": ["paramilitary", "construction laundering", "property", "organized crime", "Northern Ireland"]
    },
    {
        "subject_name": "Sun Yat-Liang",
        "aliases": ["S.Y. Liang", "Sun Y.L."],
        "headline": "Macau Casino Junket Operator Charged in $5B Underground Banking Scheme",
        "source": "South China Morning Post",
        "date": "2023-08-30",
        "category": "MONEY_LAUNDERING",
        "severity": "CRITICAL",
        "summary": "Sun Yat-Liang, one of Macau's largest casino junket operators, has been charged with running an underground banking system that moved over $5 billion for Chinese nationals seeking to evade capital controls. The operation used VIP gambling rooms as a front to convert Chinese yuan into foreign currencies.",
        "countries": ["China", "Macau", "Philippines"],
        "keywords": ["junket operator", "underground banking", "capital flight", "casino", "currency conversion"]
    },
    {
        "subject_name": "Amara Okafor",
        "aliases": ["A. Okafor", "Amara O."],
        "headline": "Nigerian Fintech CEO Arrested for Operating Unlicensed Money Transfer Service",
        "source": "Bloomberg",
        "date": "2024-09-12",
        "category": "FINANCIAL_CRIME",
        "severity": "MEDIUM",
        "summary": "Amara Okafor, CEO of a Lagos-based fintech startup, has been arrested for operating an unlicensed money transfer service that processed over $200 million in transactions without proper AML controls. The service was allegedly used by fraudsters and money launderers to move funds across West Africa and Europe.",
        "countries": ["Nigeria", "United Kingdom", "Ghana"],
        "keywords": ["fintech", "unlicensed MSB", "money transfer", "AML failure", "West Africa"]
    },
    {
        "subject_name": "Carlos Alberto Mendoza",
        "aliases": ["C. Mendoza", "Carlos A.M."],
        "headline": "Guatemalan Judge Arrested for Accepting Bribes to Release Drug Traffickers",
        "source": "Reuters",
        "date": "2023-12-28",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Carlos Alberto Mendoza, a Guatemalan Supreme Court judge, has been arrested for systematically accepting bribes to release imprisoned drug traffickers and dismiss cases. Over $8 million in bribes were traced to his accounts in Panama and Belize, with the scheme operating for over five years.",
        "countries": ["Guatemala", "Panama", "Belize"],
        "keywords": ["judicial corruption", "drug trafficking", "bribery", "obstruction of justice", "Central America"]
    },
    {
        "subject_name": "Phoenix Mining Consortium",
        "aliases": ["Phoenix Mining", "PMC Group", "Phoenix MC"],
        "headline": "Australian Mining Company Accused of Massive Environmental Fraud in Papua New Guinea",
        "source": "The Guardian",
        "date": "2024-03-10",
        "category": "ENVIRONMENTAL",
        "severity": "HIGH",
        "summary": "Phoenix Mining Consortium faces charges for falsifying environmental impact assessments and illegally dumping mining waste into river systems in Papua New Guinea. The fraud enabled the company to avoid $300 million in environmental remediation costs while causing irreversible damage to indigenous communities' water sources.",
        "countries": ["Australia", "Papua New Guinea"],
        "keywords": ["environmental fraud", "mining", "pollution", "indigenous rights", "waste dumping"]
    },
    {
        "subject_name": "Bakary Toure",
        "aliases": ["B. Toure", "Bakary T."],
        "headline": "Senegalese Politician Charged with Embezzling COVID-19 Relief Funds",
        "source": "BBC News",
        "date": "2023-04-25",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Bakary Toure, a senior Senegalese government official, has been charged with embezzling over $30 million from COVID-19 emergency relief funds. The money was allegedly diverted through phantom procurement contracts and channeled to personal accounts in Morocco and France.",
        "countries": ["Senegal", "Morocco", "France"],
        "keywords": ["COVID fraud", "embezzlement", "relief funds", "procurement fraud", "government official"]
    },
    {
        "subject_name": "Wolfgang Brandt",
        "aliases": ["W. Brandt", "Wolf Brandt"],
        "headline": "German Auto Industry Executive Convicted in Emissions Test Fraud and Bribery Scandal",
        "source": "Financial Times",
        "date": "2024-07-22",
        "category": "FRAUD",
        "severity": "HIGH",
        "summary": "Wolfgang Brandt, a senior executive at a German automotive supplier, has been convicted of orchestrating emissions test fraud and bribing regulatory officials. The scheme affected over 2 million vehicles and involved bribes totaling EUR 15 million to inspection officials across Germany and Italy.",
        "countries": ["Germany", "Italy"],
        "keywords": ["emissions fraud", "automotive", "bribery", "regulatory capture", "environmental fraud"]
    },
    {
        "subject_name": "Miriam Achola Odhiambo",
        "aliases": ["M. Odhiambo", "Miriam A."],
        "headline": "Kenyan Bank Manager Convicted of Facilitating Money Laundering for Somalia-Based Networks",
        "source": "Reuters",
        "date": "2023-07-08",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "Miriam Achola Odhiambo, a branch manager at a Kenyan commercial bank, has been convicted of deliberately circumventing AML controls to facilitate suspicious transactions totaling $45 million. The funds were linked to networks operating between Kenya and Somalia with suspected ties to terrorist financing.",
        "countries": ["Kenya", "Somalia"],
        "keywords": ["bank complicity", "AML failure", "suspicious transactions", "East Africa", "terrorism link"]
    },
    {
        "subject_name": "Anatoly Grigoryev",
        "aliases": ["A. Grigoryev", "Anatoly G."],
        "headline": "Russian Steel Magnate Sanctioned by EU for Funding War Efforts in Ukraine",
        "source": "Bloomberg",
        "date": "2024-04-08",
        "category": "SANCTIONS_EVASION",
        "severity": "CRITICAL",
        "summary": "Anatoly Grigoryev, a Russian steel industry oligarch, has been added to EU sanctions lists for providing financial support to Russia's military operations in Ukraine. His assets worth EUR 2.3 billion across Europe have been frozen, and investigations reveal complex schemes to move wealth through Central Asian intermediaries.",
        "countries": ["Russia", "Kazakhstan", "Turkey", "Germany"],
        "keywords": ["sanctions", "oligarch", "war financing", "asset freeze", "Russia-Ukraine"]
    },
    {
        "subject_name": "Patricia Dos Santos Lima",
        "aliases": ["P. Dos Santos", "Patricia L."],
        "headline": "Brazilian Construction Heiress Charged in $900M Kickback Scheme with State Officials",
        "source": "Reuters",
        "date": "2023-10-05",
        "category": "BRIBERY",
        "severity": "CRITICAL",
        "summary": "Patricia Dos Santos Lima, heiress to a major Brazilian construction conglomerate, has been charged with paying over $900 million in kickbacks to state officials to secure infrastructure contracts across Brazil. The scheme mirrors earlier Lava Jato scandals and involved Swiss and Panamanian intermediary accounts.",
        "countries": ["Brazil", "Switzerland", "Panama"],
        "keywords": ["kickbacks", "construction", "Lava Jato", "infrastructure corruption", "state contracts"]
    },
    {
        "subject_name": "Faisal Ahmed Bukhari",
        "aliases": ["F. Bukhari", "Faisal A.B."],
        "headline": "Pakistani Hawala Network Operator Convicted of Financing Terrorist Training Camps",
        "source": "Wall Street Journal",
        "date": "2024-08-01",
        "category": "TERRORISM",
        "severity": "CRITICAL",
        "summary": "Faisal Ahmed Bukhari has been convicted of operating a hawala network that financed terrorist training camps along the Afghanistan-Pakistan border. Over $35 million was moved through the network over four years, funding weapons procurement, recruitment, and operations for multiple extremist groups.",
        "countries": ["Pakistan", "Afghanistan"],
        "keywords": ["hawala", "terrorism financing", "training camps", "extremism", "border regions"]
    },
    {
        "subject_name": "Valentina Kozlov",
        "aliases": ["V. Kozlov", "Valentina K."],
        "headline": "Russian-Cypriot Lawyer Disbarred for Creating Shell Company Networks for Sanctions Evasion",
        "source": "Financial Times",
        "date": "2024-02-18",
        "category": "SANCTIONS_EVASION",
        "severity": "HIGH",
        "summary": "Valentina Kozlov, a dual Russian-Cypriot national practicing law in Limassol, has been disbarred for creating networks of shell companies used by sanctioned Russian individuals to evade EU and US sanctions. She established over 200 entities across Cyprus, BVI, and Malta to disguise beneficial ownership.",
        "countries": ["Cyprus", "Russia", "British Virgin Islands", "Malta"],
        "keywords": ["shell companies", "sanctions evasion", "beneficial ownership", "lawyer complicity", "Cyprus"]
    },
    {
        "subject_name": "Samuel Obi Eze",
        "aliases": ["S. Eze", "Samuel O.E."],
        "headline": "Nigerian Senator Charged With Stealing $400M From State Education Budget",
        "source": "BBC News",
        "date": "2023-06-15",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Nigerian Senator Samuel Obi Eze has been charged with diverting over $400 million from his state's education budget over a six-year period. The funds were allegedly used to purchase luxury properties in Dubai, London, and Atlanta, while schools in his constituency crumbled.",
        "countries": ["Nigeria", "United Arab Emirates", "United Kingdom", "United States"],
        "keywords": ["education fraud", "political corruption", "budget theft", "luxury properties", "Nigeria"]
    },
    {
        "subject_name": "Klaus-Dieter Hoffman",
        "aliases": ["K.D. Hoffman", "Klaus Hoffman"],
        "headline": "German Wirecard Executive Convicted in Multi-Billion Euro Accounting Fraud",
        "source": "Financial Times",
        "date": "2024-06-05",
        "category": "FRAUD",
        "severity": "CRITICAL",
        "summary": "Klaus-Dieter Hoffman, a former senior executive at a major German payments company, has been convicted for his role in a EUR 1.9 billion accounting fraud. The scheme involved fabricating revenues from fictitious Asian business partners and deceiving auditors for years.",
        "countries": ["Germany", "Philippines", "Singapore"],
        "keywords": ["accounting fraud", "fintech", "fabricated revenue", "audit failure", "corporate fraud"]
    },
    {
        "subject_name": "Jean-Pierre Mukala",
        "aliases": ["J.P. Mukala", "Jean-Pierre M."],
        "headline": "Congolese Mining Minister Sanctioned for Conflict Mineral Trafficking",
        "source": "Reuters",
        "date": "2023-09-20",
        "category": "SANCTIONS_EVASION",
        "severity": "HIGH",
        "summary": "Jean-Pierre Mukala, DRC's former mining minister, has been sanctioned by the US for involvement in conflict mineral trafficking. He allegedly facilitated the illegal export of coltan and cobalt worth over $200 million, with proceeds funding armed groups in eastern DRC.",
        "countries": ["Democratic Republic of the Congo", "Rwanda", "Uganda"],
        "keywords": ["conflict minerals", "coltan", "cobalt", "armed groups", "sanctions"]
    },
    {
        "subject_name": "Sophia Christodoulou",
        "aliases": ["S. Christodoulou", "Sophia C."],
        "headline": "Greek Shipping Heiress Investigated for Fuel Smuggling and Tax Evasion",
        "source": "Bloomberg",
        "date": "2024-01-15",
        "category": "TAX_EVASION",
        "severity": "MEDIUM",
        "summary": "Sophia Christodoulou, heiress to a Greek shipping dynasty, is under investigation for using her fleet to smuggle fuel and evade taxes worth EUR 300 million. Ships allegedly transferred fuel at sea to avoid port inspections and customs duties across Mediterranean ports.",
        "countries": ["Greece", "Malta", "Libya", "Turkey"],
        "keywords": ["fuel smuggling", "shipping", "tax evasion", "maritime fraud", "customs evasion"]
    },
    {
        "subject_name": "Park Jung-Ho",
        "aliases": ["J.H. Park", "Park J.H."],
        "headline": "South Korean Crypto Exchange CEO Convicted in $2B Customer Fund Misappropriation",
        "source": "Bloomberg",
        "date": "2024-09-28",
        "category": "FRAUD",
        "severity": "CRITICAL",
        "summary": "Park Jung-Ho, CEO of one of South Korea's largest cryptocurrency exchanges, has been convicted of misappropriating over $2 billion in customer funds. The executive allegedly used customer deposits to fund personal investments in real estate and luxury goods while fabricating balance sheet figures.",
        "countries": ["South Korea", "Singapore"],
        "keywords": ["crypto exchange", "misappropriation", "customer funds", "Ponzi", "exchange fraud"]
    },
    {
        "subject_name": "Ibrahim Mahmoud Al-Khatib",
        "aliases": ["I. Al-Khatib", "Ibrahim M."],
        "headline": "Jordanian Businessman Convicted of Smuggling Precursor Chemicals to Syria",
        "source": "Reuters",
        "date": "2023-05-10",
        "category": "SANCTIONS_EVASION",
        "severity": "HIGH",
        "summary": "Ibrahim Mahmoud Al-Khatib has been convicted of smuggling precursor chemicals used in the manufacture of Captagon and other amphetamines to Syria. The operation generated over $60 million and involved falsifying shipping documents to disguise chemical shipments as legitimate pharmaceutical ingredients.",
        "countries": ["Jordan", "Syria", "Lebanon"],
        "keywords": ["precursor chemicals", "Captagon", "smuggling", "drug manufacturing", "false documentation"]
    },
    {
        "subject_name": "Victoria Ashworth-Sterling",
        "aliases": ["V. Ashworth", "Victoria A.S."],
        "headline": "British Socialite Charged With Running International Art Theft and Fraud Ring",
        "source": "The Times",
        "date": "2024-05-15",
        "category": "FRAUD",
        "severity": "MEDIUM",
        "summary": "Victoria Ashworth-Sterling, a well-connected London socialite, has been charged with operating an international art theft and fraud ring that stole and forged works worth over GBP 80 million. The network sold forged masterpieces to collectors in the Middle East and Asia through legitimate auction channels.",
        "countries": ["United Kingdom", "United Arab Emirates", "Japan"],
        "keywords": ["art fraud", "forgery", "theft", "auction fraud", "socialite"]
    },
    {
        "subject_name": "Nguyen Van Thanh",
        "aliases": ["N.V. Thanh", "Nguyen V.T."],
        "headline": "Vietnamese Banking Executive Sentenced for $500M Loan Fraud Scheme",
        "source": "Reuters",
        "date": "2023-08-05",
        "category": "FINANCIAL_CRIME",
        "severity": "CRITICAL",
        "summary": "Nguyen Van Thanh, former chairman of a Vietnamese commercial bank, has been sentenced to life imprisonment for orchestrating a $500 million fraudulent loan scheme. The executive approved loans to shell companies he secretly controlled, diverting the funds into personal real estate and overseas investments.",
        "countries": ["Vietnam", "Singapore", "Cambodia"],
        "keywords": ["loan fraud", "banking", "shell companies", "self-dealing", "Vietnam"]
    },
    {
        "subject_name": "Miguel Angel Herrera",
        "aliases": ["M. Herrera", "El Ingeniero"],
        "headline": "Salvadoran Former President's Son Charged in International Money Laundering Network",
        "source": "Bloomberg",
        "date": "2024-07-08",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "Miguel Angel Herrera, son of a former Salvadoran president, has been charged with operating an international money laundering network that processed over $350 million in illicit funds. The network used real estate investments in the US, cryptocurrency exchanges, and Central American shell companies to clean proceeds from corruption and drug trafficking.",
        "countries": ["El Salvador", "United States", "Guatemala", "Panama"],
        "keywords": ["money laundering", "PEP family", "real estate", "cryptocurrency", "Central America"]
    },
    {
        "subject_name": "Oluwaseun Adeyemi",
        "aliases": ["O. Adeyemi", "Seun A."],
        "headline": "Nigerian Oil Trader Convicted of Bunkering and Money Laundering in Dutch Court",
        "source": "Financial Times",
        "date": "2023-11-28",
        "category": "MONEY_LAUNDERING",
        "severity": "HIGH",
        "summary": "Oluwaseun Adeyemi, a Nigerian oil trader based in Rotterdam, has been convicted by a Dutch court for participating in a crude oil bunkering operation worth over EUR 180 million. Stolen Nigerian crude was sold through European trading houses, with proceeds laundered through a network of accounts in the Netherlands, Switzerland, and Dubai.",
        "countries": ["Nigeria", "Netherlands", "Switzerland", "United Arab Emirates"],
        "keywords": ["oil bunkering", "crude theft", "trading", "Netherlands", "oil laundering"]
    },
    {
        "subject_name": "Abdullah Karim Zayed",
        "aliases": ["A.K. Zayed", "Abdullah Z."],
        "headline": "Bahraini Bank CEO Removed After $1.2B in Suspicious Transactions Discovered",
        "source": "Wall Street Journal",
        "date": "2024-08-28",
        "category": "MONEY_LAUNDERING",
        "severity": "CRITICAL",
        "summary": "Abdullah Karim Zayed has been removed as CEO of a Bahraini bank after regulators discovered over $1.2 billion in suspicious transactions linked to Iranian sanctions evasion. The bank allegedly maintained secret accounts for Iranian entities and processed transactions through correspondent banking relationships without proper screening.",
        "countries": ["Bahrain", "Iran", "Iraq"],
        "keywords": ["banking", "sanctions evasion", "Iran", "correspondent banking", "regulatory action"]
    },
    {
        "subject_name": "Tatiana Voloshina",
        "aliases": ["T. Voloshina", "Tatiana V."],
        "headline": "Ukrainian Businesswoman Charged With Human Trafficking Ring Across Eastern Europe",
        "source": "Europol Press Release",
        "date": "2024-03-20",
        "category": "HUMAN_TRAFFICKING",
        "severity": "CRITICAL",
        "summary": "Tatiana Voloshina has been charged with operating a human trafficking network that exploited over 500 women from Ukraine, Moldova, and Romania. Victims were trafficked into forced labor and sexual exploitation across Western Europe, generating estimated profits of EUR 40 million over six years.",
        "countries": ["Ukraine", "Moldova", "Romania", "Germany", "France"],
        "keywords": ["human trafficking", "sexual exploitation", "forced labor", "Eastern Europe", "organized crime"]
    },
    {
        "subject_name": "Rashid Omar Juma",
        "aliases": ["R. Juma", "Rashid O.J."],
        "headline": "Tanzanian Ivory Trafficking Kingpin Sentenced to 30 Years",
        "source": "BBC News",
        "date": "2023-03-28",
        "category": "ENVIRONMENTAL",
        "severity": "HIGH",
        "summary": "Rashid Omar Juma has been sentenced to 30 years for leading one of East Africa's largest ivory trafficking syndicates. The network is responsible for the poaching of over 10,000 elephants across Tanzania, Mozambique, and Kenya, with ivory shipped to China and Vietnam through a network of corrupt officials.",
        "countries": ["Tanzania", "Mozambique", "Kenya", "China", "Vietnam"],
        "keywords": ["ivory trafficking", "poaching", "wildlife crime", "smuggling", "elephants"]
    },
    {
        "subject_name": "Werner Gruber",
        "aliases": ["W. Gruber", "Werner G."],
        "headline": "Austrian Private Banker Charged With Helping Dictator's Family Hide Looted Wealth",
        "source": "Financial Times",
        "date": "2024-06-12",
        "category": "CORRUPTION",
        "severity": "HIGH",
        "summary": "Werner Gruber, a senior Austrian private banker, has been charged with helping the family of an African dictator hide over EUR 750 million in looted state wealth. The funds were concealed in a complex network of Austrian, Liechtenstein, and Singapore-based trusts and investment vehicles.",
        "countries": ["Austria", "Liechtenstein", "Singapore", "Equatorial Guinea"],
        "keywords": ["private banking", "kleptocracy", "looted wealth", "trusts", "dictator family"]
    },
]


OCCUPATION_RISK_DATABASE = [
    {
        "category": "Head of State / Senior Government Official",
        "risk_level": "HIGH",
        "income_band": "VERY_HIGH",
        "description": "Politically exposed persons with authority over public funds, regulatory decisions, and government contracts present elevated corruption and bribery risks."
    },
    {
        "category": "Member of Parliament / Legislator",
        "risk_level": "HIGH",
        "income_band": "HIGH",
        "description": "Lawmakers have influence over legislation and budgets, making them targets for bribery and susceptible to corrupt enrichment."
    },
    {
        "category": "Military / Defense Official",
        "risk_level": "HIGH",
        "income_band": "HIGH",
        "description": "Defense procurement involves large contracts with limited transparency, creating significant corruption and diversion risks."
    },
    {
        "category": "Judge / Senior Judicial Official",
        "risk_level": "HIGH",
        "income_band": "HIGH",
        "description": "Judicial officials can influence legal outcomes and are potential targets for bribery, particularly in jurisdictions with weak oversight."
    },
    {
        "category": "Ambassador / Senior Diplomat",
        "risk_level": "HIGH",
        "income_band": "HIGH",
        "description": "Diplomatic immunity and international access create opportunities for abuse, including sanctions evasion and illicit fund transfers."
    },
    {
        "category": "Casino / Gaming Industry",
        "risk_level": "HIGH",
        "income_band": "VARIABLE",
        "description": "Casinos handle large cash volumes and offer chip-based value transfer, making them inherently vulnerable to money laundering."
    },
    {
        "category": "Cryptocurrency / Digital Asset Business",
        "risk_level": "HIGH",
        "income_band": "VARIABLE",
        "description": "Pseudonymous transactions, cross-border ease of transfer, and evolving regulations make crypto businesses high-risk for money laundering and fraud."
    },
    {
        "category": "Arms / Weapons Dealer",
        "risk_level": "HIGH",
        "income_band": "VERY_HIGH",
        "description": "Arms dealing involves high-value cross-border transactions, sanctions risks, and connections to conflict zones and sanctioned entities."
    },
    {
        "category": "Money Service Business / Foreign Exchange",
        "risk_level": "HIGH",
        "income_band": "VARIABLE",
        "description": "MSBs and forex businesses move large volumes of funds across borders with potential for structuring, layering, and serving illicit customers."
    },
    {
        "category": "Precious Metals / Gemstone Dealer",
        "risk_level": "HIGH",
        "income_band": "VERY_HIGH",
        "description": "High-value, easily transportable assets with opaque pricing make precious metals and gems ideal vehicles for money laundering and sanctions evasion."
    },
    {
        "category": "Shell Company Director / Nominee Director",
        "risk_level": "HIGH",
        "income_band": "VARIABLE",
        "description": "Professional nominee directors may front for hidden beneficial owners seeking to obscure illicit fund flows or evade sanctions."
    },
    {
        "category": "Import / Export Trading",
        "risk_level": "HIGH",
        "income_band": "VARIABLE",
        "description": "International trade is vulnerable to trade-based money laundering through invoice manipulation, over/under-shipping, and phantom shipments."
    },
    {
        "category": "Offshore Trust / Corporate Service Provider",
        "risk_level": "HIGH",
        "income_band": "HIGH",
        "description": "Trust and corporate service providers create complex structures that can be used to hide beneficial ownership and facilitate money laundering."
    },
    {
        "category": "Private Banking / Wealth Management",
        "risk_level": "HIGH",
        "income_band": "VERY_HIGH",
        "description": "Managing large wealth portfolios with high-net-worth and ultra-high-net-worth clients presents elevated risks of handling proceeds of corruption."
    },
    {
        "category": "Senior Executive - State-Owned Enterprise",
        "risk_level": "HIGH",
        "income_band": "VERY_HIGH",
        "description": "Executives at state enterprises combine political connections with commercial authority, creating significant embezzlement and kickback risks."
    },
    {
        "category": "Real Estate Agent / Developer",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Real estate transactions involve large sums, complex ownership structures, and opportunities for price manipulation used in money laundering."
    },
    {
        "category": "Construction Company Owner",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Construction involves cash-intensive operations, subcontracting chains, and government contracts susceptible to bid-rigging and kickbacks."
    },
    {
        "category": "Legal Services / Lawyer",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Lawyers handle client funds, create legal structures, and benefit from privilege protections that can be exploited for money laundering."
    },
    {
        "category": "Accountant / Auditor",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Accountants have access to financial systems and can facilitate fraudulent reporting, tax evasion, and money laundering through professional expertise."
    },
    {
        "category": "Non-Profit Organization / NGO Director",
        "risk_level": "MEDIUM",
        "income_band": "MEDIUM",
        "description": "Non-profits can be exploited for terrorism financing, aid diversion, or used as conduits for moving funds across borders under charitable cover."
    },
    {
        "category": "Religious Organization Leader",
        "risk_level": "MEDIUM",
        "income_band": "VARIABLE",
        "description": "Religious organizations receive donations with limited reporting requirements and oversight, creating potential for fund diversion and terrorism financing."
    },
    {
        "category": "Used Car Dealer",
        "risk_level": "MEDIUM",
        "income_band": "MEDIUM",
        "description": "Cash-intensive business with subjective asset valuations that can be exploited for money laundering through over/under-valuation of vehicles."
    },
    {
        "category": "Art Dealer / Gallery Owner",
        "risk_level": "MEDIUM",
        "income_band": "VARIABLE",
        "description": "Art market lacks transparency in pricing, allows anonymous purchases through intermediaries, and involves high-value portable assets ideal for laundering."
    },
    {
        "category": "Antique Dealer",
        "risk_level": "MEDIUM",
        "income_band": "MEDIUM",
        "description": "Antiques have subjective valuations and can be used to move value across borders or justify unexplained wealth through inflated pricing."
    },
    {
        "category": "Insurance Broker / Agent",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Insurance products can be used for money laundering through early policy cancellations, overpayment of premiums, and complex product structures."
    },
    {
        "category": "Consulting / Advisory Services",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Consulting fees can be inflated or fabricated to justify fund transfers, and services are difficult to verify or value objectively."
    },
    {
        "category": "Maritime / Shipping Industry",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Maritime industry involves complex ownership structures, flags of convenience, and cross-border operations vulnerable to sanctions evasion and smuggling."
    },
    {
        "category": "Travel Agency / Tour Operator",
        "risk_level": "MEDIUM",
        "income_band": "MEDIUM",
        "description": "Travel businesses handle cash, process refunds, and can be used to structure payments or justify cross-border fund movement."
    },
    {
        "category": "Cryptocurrency Mining Operator",
        "risk_level": "MEDIUM",
        "income_band": "VARIABLE",
        "description": "Mining operations can generate income that is difficult to verify and may be used to justify funds from other illicit sources."
    },
    {
        "category": "Pawnshop / Second-Hand Goods Dealer",
        "risk_level": "MEDIUM",
        "income_band": "MEDIUM",
        "description": "Cash-intensive businesses dealing in portable valuables that can be used to launder funds through buy-sell transactions."
    },
    {
        "category": "Nightclub / Entertainment Venue Owner",
        "risk_level": "MEDIUM",
        "income_band": "VARIABLE",
        "description": "Cash-intensive businesses with difficulty verifying actual revenue, making them attractive fronts for money laundering operations."
    },
    {
        "category": "Restaurant / Hospitality Owner",
        "risk_level": "MEDIUM",
        "income_band": "VARIABLE",
        "description": "Cash-intensive businesses where revenue can be inflated to introduce illicit funds into the financial system through normal-appearing deposits."
    },
    {
        "category": "Freelance Journalist / Media",
        "risk_level": "MEDIUM",
        "income_band": "VARIABLE",
        "description": "Freelance media work can provide cover for intelligence activities or be used to justify international travel and unusual payment patterns."
    },
    {
        "category": "Professional Athlete / Sports Figure",
        "risk_level": "MEDIUM",
        "income_band": "VERY_HIGH",
        "description": "High-income athletes may be targeted for investment fraud or have agents and managers who facilitate tax evasion and money laundering."
    },
    {
        "category": "Pharmaceutical Representative",
        "risk_level": "MEDIUM",
        "income_band": "HIGH",
        "description": "Pharmaceutical sales involve interaction with healthcare officials and may involve kickbacks or bribery for prescription preferences."
    },
    {
        "category": "Teacher / Professor",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Education professionals have stable, verifiable income from institutional sources with strong documentation and limited exposure to financial crime."
    },
    {
        "category": "Software Engineer / IT Professional",
        "risk_level": "LOW",
        "income_band": "HIGH",
        "description": "Technology professionals have verifiable employment with documented compensation, though freelance IT workers may require enhanced due diligence."
    },
    {
        "category": "Medical Doctor / Physician",
        "risk_level": "LOW",
        "income_band": "VERY_HIGH",
        "description": "Licensed medical professionals have verifiable credentials and income sources, though high earners may require source of wealth checks."
    },
    {
        "category": "Nurse / Healthcare Worker",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Healthcare workers have stable institutional employment with well-documented and predictable income patterns."
    },
    {
        "category": "Civil Engineer / Architect",
        "risk_level": "LOW",
        "income_band": "HIGH",
        "description": "Licensed professionals with verifiable qualifications and typically documented project-based or salaried income."
    },
    {
        "category": "Scientist / Researcher",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Academic and research professionals have institutional employment with transparent funding sources and grant documentation."
    },
    {
        "category": "Retail Worker / Shop Employee",
        "risk_level": "LOW",
        "income_band": "LOW",
        "description": "Entry-level retail employment with modest, predictable income and minimal exposure to financial crime opportunities."
    },
    {
        "category": "Government Clerk / Civil Servant (Junior)",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Junior civil servants have documented government employment with predictable salary scales and limited decision-making authority."
    },
    {
        "category": "Factory Worker / Manufacturing",
        "risk_level": "LOW",
        "income_band": "LOW",
        "description": "Industrial workers have stable employment with documented wages and minimal involvement in financial decision-making."
    },
    {
        "category": "Librarian / Archivist",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Public sector or institutional employment with modest, stable income and no exposure to financial crime risk factors."
    },
    {
        "category": "Electrician / Plumber / Tradesperson",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Skilled tradespeople typically have verifiable income through employment or licensed self-employment with customer documentation."
    },
    {
        "category": "Social Worker",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Public sector professionals with institutional employment, predictable income, and no significant financial crime exposure."
    },
    {
        "category": "Graphic Designer / Creative Professional",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Creative professionals typically have documented client relationships and verifiable project-based or salaried income."
    },
    {
        "category": "Dental Professional",
        "risk_level": "LOW",
        "income_band": "HIGH",
        "description": "Licensed dental professionals have verifiable credentials, regulated practices, and documented patient-based income."
    },
    {
        "category": "Pharmacist",
        "risk_level": "LOW",
        "income_band": "HIGH",
        "description": "Licensed pharmacists work in regulated environments with documented income from institutional or business sources."
    },
    {
        "category": "Pilot / Aviation Professional",
        "risk_level": "LOW",
        "income_band": "HIGH",
        "description": "Heavily vetted and licensed professionals with documented employment at regulated airlines or aviation companies."
    },
    {
        "category": "Veterinarian",
        "risk_level": "LOW",
        "income_band": "HIGH",
        "description": "Licensed veterinary professionals have regulated practices with documented, verifiable income sources."
    },
    {
        "category": "Farmer / Agricultural Worker",
        "risk_level": "LOW",
        "income_band": "VARIABLE",
        "description": "Agricultural income is generally verifiable through land records, crop sales, and subsidy documentation, though cash transactions require monitoring."
    },
    {
        "category": "Student",
        "risk_level": "LOW",
        "income_band": "LOW",
        "description": "Students have limited legitimate income sources; transactions disproportionate to student status should trigger enhanced monitoring."
    },
    {
        "category": "Retired / Pensioner",
        "risk_level": "LOW",
        "income_band": "MEDIUM",
        "description": "Retired individuals have predictable pension and investment income, though sudden large transactions may indicate exploitation or money muling."
    },
]
