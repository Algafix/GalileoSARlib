from enum import StrEnum

class EWMEnum(StrEnum):
    label: str

    def __new__(cls, value, label):
        obj = str.__new__(cls, value)
        obj._value_ = value
        obj.label = label
        return obj

    def __str__(self) -> str:
        return self.label

    def __repr__(self):
        return f"<{self.__class__.__name__}.{self.name}: '{self.value}' ({self.label})>"
    
    @classmethod
    def _missing_(cls, value):
        try:
            return cls.RESERVED
        except AttributeError:
            raise ValueError(f"{value!r} is not a valid {cls.__name__}")

class MessageType(EWMEnum):

    TEST = ('00', 'Test')
    ALERT = ('01', 'Alert')
    UPDATE = ('10', 'Update')
    ALL_CLEAR = ('11', 'All Clear')

class CountryRegion(EWMEnum):

    AFGHANISTAN = ('000000000', 'Afghanistan')
    ALBANIA = ('000000001', 'Albania')
    ANTARCTICA = ('000000010', 'Antarctica')
    ALGERIA = ('000000011', 'Algeria')
    AMERICAN_SAMOA = ('000000100', 'American Samoa')
    ANDORRA = ('000000101', 'Andorra')
    ANGOLA = ('000000110', 'Angola')
    ANTIGUA_AND_BARBUDA = ('000000111', 'Antigua and Barbuda')
    AZERBAIJAN = ('000001000', 'Azerbaijan')
    ARGENTINA = ('000001001', 'Argentina')
    AUSTRALIA = ('000001010', 'Australia')
    AUSTRIA = ('000001011', 'Austria')
    BAHAMAS = ('000001100', 'Bahamas (the)')
    BAHRAIN = ('000001101', 'Bahrain')
    BANGLADESH = ('000001110', 'Bangladesh')
    ARMENIA = ('000001111', 'Armenia')
    BARBADOS = ('000010000', 'Barbados')
    BELGIUM = ('000010001', 'Belgium')
    BERMUDA = ('000010010', 'Bermuda')
    BHUTAN = ('000010011', 'Bhutan')
    BOLIVIA = ('000010100', 'Bolivia (Plurinational State of)')
    BOSNIA_AND_HERZEGOVINA = ('000010101', 'Bosnia and Herzegovina')
    BOTSWANA = ('000010110', 'Botswana')
    BOUVET_ISLAND = ('000010111', 'Bouvet Island')
    BRAZIL = ('000011000', 'Brazil')
    BELIZE = ('000011001', 'Belize')
    BRITISH_INDIAN_OCEAN_TERRITORY = ('000011010', 'British Indian Ocean Territory (the)')
    SOLOMON_ISLANDS = ('000011011', 'Solomon Islands')
    VIRGIN_ISLANDS_BRITISH = ('000011100', 'Virgin Islands (British)')
    BRUNEI_DARUSSALAM = ('000011101', 'Brunei Darussalam')
    BULGARIA = ('000011110', 'Bulgaria')
    MYANMAR = ('000011111', 'Myanmar')
    BURUNDI = ('000100000', 'Burundi')
    BELARUS = ('000100001', 'Belarus')
    CAMBODIA = ('000100010', 'Cambodia')
    CAMEROON = ('000100011', 'Cameroon')
    CANADA = ('000100100', 'Canada')
    CABO_VERDE = ('000100101', 'Cabo Verde')
    CAYMAN_ISLANDS = ('000100110', 'Cayman Islands (the)')
    CENTRAL_AFRICAN_REPUBLIC = ('000100111', 'Central African Republic (the)')
    SRI_LANKA = ('000101000', 'Sri Lanka')
    CHAD = ('000101001', 'Chad')
    CHILE = ('000101010', 'Chile')
    CHINA = ('000101011', 'China')
    TAIWAN = ('000101100', 'Taiwan (Province of China)')
    CHRISTMAS_ISLAND = ('000101101', 'Christmas Island')
    COCOS_KEELING_ISLANDS = ('000101110', 'Cocos (Keeling) Islands (the)')
    COLOMBIA = ('000101111', 'Colombia')
    COMOROS = ('000110000', 'Comoros (the)')
    MAYOTTE = ('000110001', 'Mayotte')
    CONGO = ('000110010', 'Congo (the)')
    CONGO_DEMOCRATIC_REPUBLIC = ('000110011', 'Congo (the Democratic Republic of the)')
    COOK_ISLANDS = ('000110100', 'Cook Islands (the)')
    COSTA_RICA = ('000110101', 'Costa Rica')
    CROATIA = ('000110110', 'Croatia')
    CUBA = ('000110111', 'Cuba')
    CYPRUS = ('000111000', 'Cyprus')
    CZECHIA = ('000111001', 'Czechia')
    BENIN = ('000111010', 'Benin')
    DENMARK = ('000111011', 'Denmark')
    DOMINICA = ('000111100', 'Dominica')
    DOMINICAN_REPUBLIC = ('000111101', 'Dominican Republic (the)')
    ECUADOR = ('000111110', 'Ecuador')
    EL_SALVADOR = ('000111111', 'El Salvador')
    EQUATORIAL_GUINEA = ('001000000', 'Equatorial Guinea')
    ETHIOPIA = ('001000001', 'Ethiopia')
    ERITREA = ('001000010', 'Eritrea')
    ESTONIA = ('001000011', 'Estonia')
    FAROE_ISLANDS = ('001000100', 'Faroe Islands (the)')
    FALKLAND_ISLANDS = ('001000101', 'Falkland Islands (the) [Malvinas]')
    SOUTH_GEORGIA_AND_SOUTH_SANDWICH_ISLANDS = ('001000110', 'South Georgia and the South Sandwich Islands')
    FIJI = ('001000111', 'Fiji')
    FINLAND = ('001001000', 'Finland')
    ALAND_ISLANDS = ('001001001', 'Åland Islands')
    FRANCE = ('001001010', 'France')
    FRENCH_GUIANA = ('001001011', 'French Guiana')
    FRENCH_POLYNESIA = ('001001100', 'French Polynesia')
    FRENCH_SOUTHERN_TERRITORIES = ('001001101', 'French Southern Territories (the)')
    DJIBOUTI = ('001001110', 'Djibouti')
    GABON = ('001001111', 'Gabon')
    GEORGIA = ('001010000', 'Georgia')
    GAMBIA = ('001010001', 'Gambia (the)')
    PALESTINE = ('001010010', 'Palestine, State of')
    GERMANY = ('001010011', 'Germany')
    GHANA = ('001010100', 'Ghana')
    GIBRALTAR = ('001010101', 'Gibraltar')
    KIRIBATI = ('001010110', 'Kiribati')
    GREECE = ('001010111', 'Greece')
    GREENLAND = ('001011000', 'Greenland')
    GRENADA = ('001011001', 'Grenada')
    GUADELOUPE = ('001011010', 'Guadeloupe')
    GUAM = ('001011011', 'Guam')
    GUATEMALA = ('001011100', 'Guatemala')
    GUINEA = ('001011101', 'Guinea')
    GUYANA = ('001011110', 'Guyana')
    HAITI = ('001011111', 'Haiti')
    HEARD_ISLAND_AND_MCDONALD_ISLANDS = ('001100000', 'Heard Island and McDonald Islands')
    HOLY_SEE = ('001100001', 'Holy See (the)')
    HONDURAS = ('001100010', 'Honduras')
    HONG_KONG = ('001100011', 'Hong Kong')
    HUNGARY = ('001100100', 'Hungary')
    ICELAND = ('001100101', 'Iceland')
    INDIA = ('001100110', 'India')
    INDONESIA = ('001100111', 'Indonesia')
    IRAN = ('001101000', 'Iran (Islamic Republic of)')
    IRAQ = ('001101001', 'Iraq')
    IRELAND = ('001101010', 'Ireland')
    ISRAEL = ('001101011', 'Israel')
    ITALY = ('001101100', 'Italy')
    COTE_DIVOIRE = ('001101101', "Côte d'Ivoire")
    JAMAICA = ('001101110', 'Jamaica')
    JAPAN = ('001101111', 'Japan')
    KAZAKHSTAN = ('001110000', 'Kazakhstan')
    JORDAN = ('001110001', 'Jordan')
    KENYA = ('001110010', 'Kenya')
    KOREA_DEMOCRATIC_PEOPLES_REPUBLIC = ('001110011', "Korea (the Democratic People's Republic of)")
    KOREA_REPUBLIC = ('001110100', 'Korea (the Republic of)')
    KUWAIT = ('001110101', 'Kuwait')
    KYRGYZSTAN = ('001110110', 'Kyrgyzstan')
    LAO_PEOPLES_DEMOCRATIC_REPUBLIC = ('001110111', "Lao People's Democratic Republic (the)")
    LEBANON = ('001111000', 'Lebanon')
    LESOTHO = ('001111001', 'Lesotho')
    LATVIA = ('001111010', 'Latvia')
    LIBERIA = ('001111011', 'Liberia')
    LIBYA = ('001111100', 'Libya')
    LIECHTENSTEIN = ('001111101', 'Liechtenstein')
    LITHUANIA = ('001111110', 'Lithuania')
    LUXEMBOURG = ('001111111', 'Luxembourg')
    MACAO = ('010000000', 'Macao')
    MADAGASCAR = ('010000001', 'Madagascar')
    MALAWI = ('010000010', 'Malawi')
    MALAYSIA = ('010000011', 'Malaysia')
    MALDIVES = ('010000100', 'Maldives')
    MALI = ('010000101', 'Mali')
    MALTA = ('010000110', 'Malta')
    MARTINIQUE = ('010000111', 'Martinique')
    MAURITANIA = ('010001000', 'Mauritania')
    MAURITIUS = ('010001001', 'Mauritius')
    MEXICO = ('010001010', 'Mexico')
    MONACO = ('010001011', 'Monaco')
    MONGOLIA = ('010001100', 'Mongolia')
    MOLDOVA = ('010001101', 'Moldova (the Republic of)')
    MONTENEGRO = ('010001110', 'Montenegro')
    MONTSERRAT = ('010001111', 'Montserrat')
    MOROCCO = ('010010000', 'Morocco')
    MOZAMBIQUE = ('010010001', 'Mozambique')
    OMAN = ('010010010', 'Oman')
    NAMIBIA = ('010010011', 'Namibia')
    NAURU = ('010010100', 'Nauru')
    NEPAL = ('010010101', 'Nepal')
    NETHERLANDS = ('010010110', 'Netherlands (the)')
    CURACAO = ('010010111', 'Curaçao')
    ARUBA = ('010011000', 'Aruba')
    SINT_MAARTEN = ('010011001', 'Sint Maarten (Dutch part)')
    BONAIRE_SINT_EUSTATIUS_SABA = ('010011010', 'Bonaire, Sint Eustatius and Saba')
    NEW_CALEDONIA = ('010011011', 'New Caledonia')
    VANUATU = ('010011100', 'Vanuatu')
    NEW_ZEALAND = ('010011101', 'New Zealand')
    NICARAGUA = ('010011110', 'Nicaragua')
    NIGER = ('010011111', 'Niger (the)')
    NIGERIA = ('010100000', 'Nigeria')
    NIUE = ('010100001', 'Niue')
    NORFOLK_ISLAND = ('010100010', 'Norfolk Island')
    NORWAY = ('010100011', 'Norway')
    NORTHERN_MARIANA_ISLANDS = ('010100100', 'Northern Mariana Islands (the)')
    UNITED_STATES_MINOR_OUTLYING_ISLANDS = ('010100101', 'United States Minor Outlying Islands (the)')
    MICRONESIA = ('010100110', 'Micronesia (Federated States of)')
    MARSHALL_ISLANDS = ('010100111', 'Marshall Islands (the)')
    PALAU = ('010101000', 'Palau')
    PAKISTAN = ('010101001', 'Pakistan')
    PANAMA = ('010101010', 'Panama')
    PAPUA_NEW_GUINEA = ('010101011', 'Papua New Guinea')
    PARAGUAY = ('010101100', 'Paraguay')
    PERU = ('010101101', 'Peru')
    PHILIPPINES = ('010101110', 'Philippines (the)')
    PITCAIRN = ('010101111', 'Pitcairn')
    POLAND = ('010110000', 'Poland')
    PORTUGAL = ('010110001', 'Portugal')
    GUINEA_BISSAU = ('010110010', 'Guinea-Bissau')
    TIMOR_LESTE = ('010110011', 'Timor-Leste')
    PUERTO_RICO = ('010110100', 'Puerto Rico')
    QATAR = ('010110101', 'Qatar')
    REUNION = ('010110110', 'Réunion')
    ROMANIA = ('010110111', 'Romania')
    RUSSIAN_FEDERATION = ('010111000', 'Russian Federation (the)')
    RWANDA = ('010111001', 'Rwanda')
    SAINT_BARTHELEMY = ('010111010', 'Saint Barthélemy')
    SAINT_HELENA_ASCENSION_TRISTAN_DA_CUNHA = ('010111011', 'Saint Helena, Ascension and Tristan da Cunha')
    SAINT_KITTS_AND_NEVIS = ('010111100', 'Saint Kitts and Nevis')
    ANGUILLA = ('010111101', 'Anguilla')
    SAINT_LUCIA = ('010111110', 'Saint Lucia')
    SAINT_MARTIN_FRENCH_PART = ('010111111', 'Saint Martin (French part)')
    SAINT_PIERRE_MIQUELON = ('011000000', 'Saint Pierre and Miquelon')
    SAINT_VINCENT_GRENADINES = ('011000001', 'Saint Vincent and the Grenadines')
    SAN_MARINO = ('011000010', 'San Marino')
    SAO_TOME_PRINCIPE = ('011000011', 'Sao Tome and Principe')
    SAUDI_ARABIA = ('011000100', 'Saudi Arabia')
    SENEGAL = ('011000101', 'Senegal')
    SERBIA = ('011000110', 'Serbia')
    SEYCHELLES = ('011000111', 'Seychelles')
    SIERRA_LEONE = ('011001000', 'Sierra Leone')
    SINGAPORE = ('011001001', 'Singapore')
    SLOVAKIA = ('011001010', 'Slovakia')
    VIET_NAM = ('011001011', 'Viet Nam')
    SLOVENIA = ('011001100', 'Slovenia')
    SOMALIA = ('011001101', 'Somalia')
    SOUTH_AFRICA = ('011001110', 'South Africa')
    ZIMBABWE = ('011001111', 'Zimbabwe')
    SPAIN = ('011010000', 'Spain')
    SOUTH_SUDAN = ('011010001', 'South Sudan')
    SUDAN = ('011010010', 'Sudan (the)')
    WESTERN_SAHARA = ('011010011', 'Western Sahara*')
    SURINAME = ('011010100', 'Suriname')
    SVALBARD_JAN_MAYEN = ('011010101', 'Svalbard and Jan Mayen')
    ESWATINI = ('011010110', 'Eswatini')
    SWEDEN = ('011010111', 'Sweden')
    SWITZERLAND = ('011011000', 'Switzerland')
    SYRIAN_ARAB_REPUBLIC = ('011011001', 'Syrian Arab Republic (the)')
    TAJIKISTAN = ('011011010', 'Tajikistan')
    THAILAND = ('011011011', 'Thailand')
    TOGO = ('011011100', 'Togo')
    TOKELAU = ('011011101', 'Tokelau')
    TONGA = ('011011110', 'Tonga')
    TRINIDAD_AND_TOBAGO = ('011011111', 'Trinidad and Tobago')
    UNITED_ARAB_EMIRATES = ('011100000', 'United Arab Emirates (the)')
    TUNISIA = ('011100001', 'Tunisia')
    TURKEY = ('011100010', 'Turkey')
    TURKMENISTAN = ('011100011', 'Turkmenistan')
    TURKS_AND_CAICOS_ISLANDS = ('011100100', 'Turks and Caicos Islands (the)')
    TUVALU = ('011100101', 'Tuvalu')
    UGANDA = ('011100110', 'Uganda')
    UKRAINE = ('011100111', 'Ukraine')
    NORTH_MACEDONIA = ('011101000', 'North Macedonia')
    EGYPT = ('011101001', 'Egypt')
    UNITED_KINGDOM = ('011101010', 'United Kingdom of Great Britain and Northern Ireland (the)')
    GUERNSEY = ('011101011', 'Guernsey')
    JERSEY = ('011101100', 'Jersey')
    ISLE_OF_MAN = ('011101101', 'Isle of Man')
    TANZANIA = ('011101110', 'Tanzania, United Republic of')
    UNITED_STATES_OF_AMERICA = ('011101111', 'United States of America (the)')
    VIRGIN_ISLANDS_US = ('011110000', 'Virgin Islands (U.S.)')
    BURKINA_FASO = ('011110001', 'Burkina Faso')
    URUGUAY = ('011110010', 'Uruguay')
    UZBEKISTAN = ('011110011', 'Uzbekistan')
    VENEZUELA = ('011110100', 'Venezuela (Bolivarian Republic of)')
    WALLIS_AND_FUTUNA = ('011110101', 'Wallis and Futuna')
    SAMOA = ('011110110', 'Samoa')
    YEMEN = ('011110111', 'Yemen')
    ZAMBIA = ('011111000', 'Zambia')
    EU_ORGANISATIONS = ('111110100', 'EU Organisations')
    UN_ORGANISATIONS = ('111110101', 'UN Organisations')
    INTERNATIONAL_ORGANISATIONS = ('111110110', 'International Organisations')
    RESERVED = ('111111111', 'Reserved')
    
class Hazard(EWMEnum):
    NOT_USED = ('0000000', 'Not used')
    # CBRNE hazards
    CBRNE_AIR_STRIKE = ('0000001', 'CBRNE - Air strike')
    CBRNE_ATTACK_ON_IT_SYSTEMS = ('0000010', 'CBRNE - Attack on IT systems')
    CBRNE_ATTACK_WITH_NUCLEAR_WEAPONS = ('0000011', 'CBRNE - Attack with nuclear weapons')
    CBRNE_BIOLOGICAL_HAZARD = ('0000100', 'CBRNE - Biological hazard')
    CBRNE_CHEMICAL_HAZARD = ('0000101', 'CBRNE - Chemical hazard')
    CBRNE_EXPLOSIVE_HAZARD = ('0000110', 'CBRNE - Explosive hazard')
    CBRNE_METEORITE_IMPACT = ('0000111', 'CBRNE - Meteorite impact')
    CBRNE_MISSILE_ATTACK = ('0001000', 'CBRNE – Missile attack')
    CBRNE_NUCLEAR_HAZARD = ('0001001', 'CBRNE - Nuclear hazard')
    CBRNE_NUCLEAR_POWER_STATION_ACCIDENT = ('0001010', 'CBRNE - Nuclear power station accident')
    CBRNE_RADIOLOGICAL_HAZARD = ('0001011', 'CBRNE - Radiological hazard')
    CBRNE_SATELLITE_SPACE_REENTRY_DEBRIS = ('0001100', 'CBRNE - Satellite/space re-entry debris')
    CBRNE_SIREN_TEST = ('0001101', 'CBRNE - Siren test')
    # Environmental hazards
    ENVIRONMENT_ACID_RAIN = ('0001110', 'ENVIRONMENT - Acid rain')
    ENVIRONMENT_AIR_POLLUTION = ('0001111', 'ENVIRONMENT - Air pollution')
    ENVIRONMENT_CONTAMINATED_DRINKING_WATER = ('0010000', 'ENVIRONMENT - Contaminated drinking water')
    ENVIRONMENT_GAS_LEAK = ('0010001', 'ENVIRONMENT - Gas leak')
    ENVIRONMENT_MARINE_POLLUTION = ('0010010', 'ENVIRONMENT - Marine pollution')
    ENVIRONMENT_NOISE_POLLUTION = ('0010011', 'ENVIRONMENT - Noise pollution')
    ENVIRONMENT_PLAGUE_OF_INSECTS = ('0010100', 'ENVIRONMENT - Plague of insects')
    ENVIRONMENT_RIVER_POLLUTION = ('0010101', 'ENVIRONMENT - River pollution')
    ENVIRONMENT_SUSPENDED_DUST = ('0010110', 'ENVIRONMENT – Suspended dust')
    ENVIRONMENT_UV_RADIATION = ('0010111', 'ENVIRONMENT – UV radiation')
    # Fire hazards
    FIRE_CONFLAGRATION = ('0011000', 'FIRE – Conflagration')
    FIRE_BRIGADE_DEPLOYMENT = ('0011001', 'FIRE - Fire brigade deployment')
    FIRE_GASES = ('0011010', 'FIRE - Fire gases')
    FIRE_FOREST_FIRE = ('0011011', 'FIRE - Forest fire')
    FIRE_FUMES = ('0011100', 'FIRE - Fumes')
    FIRE_ODOR_NUISANCE = ('0011101', 'FIRE - Odour nuisance')
    FIRE_RISK_OF_FIRE = ('0011110', 'FIRE - Risk of fire')
    FIRE_STRUCTURE_FIRE_INDUSTRIAL_FIRE = ('0011111', 'FIRE - Structure fire / Industrial fire')
    # Geological hazards
    GEO_ASH_FALL = ('0100000', 'GEO - Ash fall')
    GEO_AVALANCHE_RISK = ('0100001', 'GEO - Avalanche risk')
    GEO_CRACK_IN_GROUND_SINKHOLE = ('0100010', 'GEO - Crack in the ground/sinkhole')
    GEO_DEBRIS_FLOW = ('0100011', 'GEO - Debris flow')
    GEO_EARTHQUAKE = ('0100100', 'GEO - Earthquake')
    GEO_GEOMAGNETIC_OR_SOLAR_STORM = ('0100101', 'GEO - Geomagnetic or solar storm')
    GEO_GLACIAL_ICE_AVALANCHE = ('0100110', 'GEO - Glacial ice avalanche')
    GEO_LANDSLIDE = ('0100111', 'GEO - Landslide')
    GEO_LAVA_FLOW = ('0101000', 'GEO - Lava flow')
    GEO_PYROCLASTIC_FLOW = ('0101001', 'GEO - Pyroclastic flow')
    GEO_SNOWDRIFTS = ('0101010', 'GEO - Snowdrifts')
    GEO_TIDAL_WAVE = ('0101011', 'GEO - Tidal wave')
    GEO_TSUNAMI = ('0101100', 'GEO - Tsunami')
    GEO_VOLCANIC_MUD_FLOW = ('0101101', 'GEO - Volcanic mud flow')
    GEO_VOLCANO_ERUPTION = ('0101110', 'GEO - Volcano eruption')
    GEO_WIND_WAVE_STORM_SURGE = ('0101111', 'GEO - Wind/wave/storm surge')
    # Health hazards
    HEALTH_EPOIZOOTIC = ('0110000', 'HEALTH - Epizootic')
    HEALTH_FOOD_SAFETY_ALERT = ('0110001', 'HEALTH - Food safety alert')
    HEALTH_HAZARD = ('0110010', 'HEALTH - Health hazard')
    HEALTH_PANDEMIC = ('0110011', 'HEALTH - Pandemic')
    HEALTH_PEST_INFESTATION = ('0110100', 'HEALTH - Pest infestation')
    HEALTH_RISK_OF_INFECTION = ('0110101', 'HEALTH - Risk of infection')
    # Infrastructure hazards
    INFRASTRUCTURE_BUILDING_COLLAPSE = ('0110110', 'INFRASTRUCTURE - Building collapse')
    INFRASTRUCTURE_EMERGENCY_NUMBER_OUTAGE = ('0110111', 'INFRASTRUCTURE - Emergency number outage')
    INFRASTRUCTURE_GAS_SUPPLY_OUTAGE = ('0111000', 'INFRASTRUCTURE - Gas supply outage')
    INFRASTRUCTURE_OUTAGE_OF_IT_SYSTEMS = ('0111001', 'INFRASTRUCTURE - Outage of IT systems')
    INFRASTRUCTURE_POWER_OUTAGE = ('0111010', 'INFRASTRUCTURE - Power outage')
    INFRASTRUCTURE_RAW_SEWAGE = ('0111011', 'INFRASTRUCTURE - Raw sewage')
    INFRASTRUCTURE_TELEPHONE_LINE_OUTAGE = ('0111100', 'INFRASTRUCTURE - Telephone line outage')
    # Meteorological hazards
    MET_BLACK_ICE = ('0111101', 'MET - Black Ice')
    MET_COASTAL_FLOODING = ('0111110', 'MET - Coastal flooding')
    MET_COLD_WAVE = ('0111111', 'MET - Cold wave')
    MET_DERECHO = ('1000000', 'MET - Derecho')
    MET_DROUGHT = ('1000001', 'MET - Drought')
    MET_DUST_STORM = ('1000010', 'MET - Dust storm')
    MET_FLOATING_ICE_ICEBERGS = ('1000011', 'MET - Floating ice / icebergs')
    MET_FLOOD = ('1000100', 'MET - Flood')
    MET_FOG = ('1000101', 'MET - Fog')
    MET_HAIL = ('1000110', 'MET - Hail')
    MET_HEAT_WAVE = ('1000111', 'MET - Heat wave')
    MET_LIGHTNING = ('1001000', 'MET - Lightning')
    MET_POLLENS = ('1001001', 'MET - Pollens')
    MET_RAINFALL = ('1001010', 'MET - Rainfall')
    MET_SNOW_STORM_BLIZZARD = ('1001011', 'MET - Snow storm / blizzard')
    MET_SNOWFALL = ('1001100', 'MET - Snowfall')
    MET_STORM_OR_THUNDERSTORM = ('1001101', 'MET - Storm or thunderstorm')
    MET_THAWING = ('1001110', 'MET - Thawing')
    MET_TORNADO = ('1001111', 'MET - Tornado')
    MET_TROPICAL_CYCLONE_HURRICANE = ('1010000', 'MET - Tropical cyclone (hurricane)')
    MET_WIND_CHILL_FROST = ('1010001', 'MET - Wind chill/frost')
    MET_TROPICAL_CYCLONE_TYPHOON = ('1010010', 'MET - Tropical cyclone (typhoon)')
    # Rescue hazards
    RESCUE_DAM_FAILURE_OR_BURSTING_OF_A_DAM = ('1010011', 'RESCUE - Dam failure or bursting of a dam')
    RESCUE_DIKE_FAILURE_OR_BURSTING_OF_A_DIKE = ('1010100', 'RESCUE - Dike failure or bursting of a dike')
    RESCUE_EXPLOSIVE_ORDNANCE_DISPOSAL = ('1010101', 'RESCUE - Explosive ordnance disposal')
    RESCUE_FACTORY_ACCIDENT = ('1010110', 'RESCUE - Factory accident')
    RESCUE_MINE_HAZARD = ('1010111', 'RESCUE - Mine hazard')
    # Safety hazards
    SAFETY_BOMB_AMMUNITION_DISCOVERY = ('1011000', 'SAFETY - Bomb/ammunition discovery')
    SAFETY_DEMONSTRATION = ('1011001', 'SAFETY - Demonstration')
    SAFETY_HAZARDOUS_MATERIAL_ACCIDENT = ('1011010', 'SAFETY - Hazardous material accident')
    SAFETY_LIFE_THREATENING_SITUATION = ('1011011', 'SAFETY - Life Threatening situation')
    SAFETY_MAJOR_EVENT = ('1011100', 'SAFETY - Major event')
    SAFETY_MISSING_PERSON_ABDUCTION = ('1011101', 'SAFETY - Missing person/abduction')
    SAFETY_RISK_OF_EXPLOSION = ('1011110', 'SAFETY - Risk of explosion')
    SAFETY_SAFETY_WARNING = ('1011111', 'SAFETY - Safety warning')
    SAFETY_UNDEFINED_FLYING_OBJECT = ('1100000', 'SAFETY - Undefined flying object')
    SAFETY_UNIDENTIFIED_ANIMAL = ('1100001', 'SAFETY - Unidentified animal')
    # Security hazards
    SECURITY_CHEMICAL_ATTACK = ('1100010', 'SECURITY - Chemical attack')
    SECURITY_GUERRILLA_ATTACK = ('1100011', 'SECURITY - Guerrilla attack')
    SECURITY_HIJACK = ('1100100', 'SECURITY - Hijack')
    SECURITY_SHOOTING_OR_DANGER_DUE_TO_WEAPONS = ('1100101', 'SECURITY - Shooting or danger due to weapons')
    SECURITY_SPECIAL_FORCES_ATTACK = ('1100110', 'SECURITY - Special forces attack')
    SECURITY_TERRORISM = ('1100111', 'SECURITY - Terrorism')
    # Transport hazards
    TRANSPORT_AIRCRAFT_CRASH = ('1101000', 'TRANSPORT - Aircraft crash')
    TRANSPORT_BRIDGE_COLLAPSE = ('1101001', 'TRANSPORT - Bridge collapse')
    TRANSPORT_DANGEROUS_GOODS_ACCIDENT = ('1101010', 'TRANSPORT - Dangerous goods accident')
    TRANSPORT_INLAND_WATERWAY_TRANSPORT_ACCIDENT = ('1101011', 'TRANSPORT - Inland waterway transport accident')
    TRANSPORT_NAUTICAL_DISASTER_MARITIME_MARINE_SECURITY = ('1101100', 'TRANSPORT - Nautical disaster/Maritime/Marine Security')
    TRANSPORT_OIL_SPILL = ('1101101', 'TRANSPORT - Oil spill')
    TRANSPORT_ROAD_TRAFFIC_INCIDENT = ('1101110', 'TRANSPORT - Road traffic incident')
    TRANSPORT_TRAIN_RAIL_ACCIDENT = ('1101111', 'TRANSPORT - Train/rail accident')
    TRANSPORT_TUNNEL_ACCIDENT = ('1110000', 'TRANSPORT - Tunnel accident')
    # Other
    OTHER_TEST_ALERT = ('1110001', 'OTHER - Test alert')
    RESERVED = ('1111111', 'Reserved')

class Severity(EWMEnum):

    UNKNOWN = ('00', 'Unknown')
    MODERATE = ('01', 'Moderate - possible threat to life or property')
    SEVERE = ('10', 'Severe - Significant threat to life or property')
    EXTREME = ('11', 'Extreme - Extraordinary threat to life or property')

class HazardDuration(EWMEnum):

    UNKNOWN = ('00', 'Unknown')
    LESS_6_HOURS = ('01', 'less than 6 hours')
    BETWEEN_6_AND_12_HOURS = ('10', 'between 6 and 12 hours')
    BETWEEN_12_AND_24_HOURS = ('11', 'between 12 and 24 hours')
    
class LibrarySelection(EWMEnum):
    INTERNATIONAL = ('0', 'International library')
    NATIONAL = ('1', 'Country/region library')

class InternationalLibraryA(EWMEnum):
    IC_A01 = ('00000', "reserved")
    IC_A02 = ('00001', "You are in the danger zone, leave the area immediately. Listen to radio or media for directions and information.")
    IC_A03 = ('00010', "You are in the danger zone, leave the area immediately and reach the evacuation point indicated by the area plotted in yellow. Listen to radio or media for directions and information.")
    IC_A04 = ('00011', "Seek shelter in a building immediately. Stay under cover and stay informed.")
    IC_A05 = ('00100', "Seek out a cellar or interior rooms on lower floors.")
    IC_A06 = ('00101', "If you are in alpine terrain, start descending immediately and seek for shelter.")
    IC_A07 = ('00110', "Quickly move into interior rooms. If you are in a vehicle: Stop driving immediately on the edge of the road. If a building is nearby, seek shelter in that building.")
    IC_A08 = ('00111', "If you are in open terrain and you cannot find shelter, lie face-down on the ground and protect your head and neck with your hands, in a hollow where possible.")
    IC_A09 = ('01000', "Prepare for evacuation. Take only the essentials with you, especially ID cards, passport, credit cards and cash. Evacuate only after the instruction of the emergency authorities.")
    IC_A10 = ('01001', "Prepare emergency food and relief material: Check and restock your equipment and supplies of water, food, medicine, cash and batteries.")
    IC_A11 = ('01010', "Stay away from glass surfaces such as windows and glass doors. There is a risk of injury from glass splinters.")
    IC_A12 = ('01011', "Reduce your power consumption to a minimum.")
    IC_A13 = ('01100', "Reduce your water consumption to a minimum.")
    IC_A14 = ('01101', "Boil water before drinking it or using it in the kitchen.")
    IC_A15 = ('01110', "Keep at least one metre away from any conversation partners. Avoid physical contact with other people such as kissing and shaking hands. Wash your hands regularly and thoroughly.")
    IC_A16 = ('01111', "Do not drink any tap water. Avoid any skin contact with tap water. Only drink mineral water from a bottle. Turn off the water supply to your house.")
    IC_A17 = ('10000', "Watch out for escaping gas. This can be indicated by hissing noises or a typical gas odour. Do not use matches, lighters or the like: naked flames in combination with leaking gas can lead to explosions and fires.")
    IC_A18 = ('10001', "Do not go outside and do not use your car.")
    IC_A19 = ('10010', "Do not touch any objects that seem suspicious to you. Debris can cause additional hazards such as fires and explosions. Inform the emergency services about damage and debris.")
    IC_A20 = ('10011', "Do not enter smoke-filled rooms. Deadly gases can form there.")
    IC_A21 = ('10100', "Do not enter cellars or underground car parks.")
    IC_A22 = ('10101', "Do not leave pets or livestock outside.")
    IC_A23 = ('10110', "Do not touch any dead animals. Report any findings of dead wild animals to the authorities.")
    IC_A24 = ('10111', "Avoid driving.")
    IC_A25 = ('11000', "Avoid all items with metal parts such as umbrellas and bicycles. Do not bathe or shower during a thunderstorm. Bathing and showering can be life-threatening.")
    IC_A26 = ('11001', "Avoid rooms directly underneath the roof truss. Avoid very large rooms, such as halls, in which the ceiling is not supported by pillars.")
    IC_A27 = ('11010', "Avoid going outdoors. Keep away from trees, towers and masts. Keep at least 20 m away from power lines. Watch out for flying objects and falling objects.")
    IC_A28 = ('11011', "Avoid the danger area.")
    IC_A29 = ('11100', "Avoid going out when it is not necessary.")
    IC_A30 = ('11101', "This is only a test. You do not have to take any action or to adopt any particular sheltering behaviour.")
    IC_A31 = ('11110', "This replaces the warning previously in effect for this area.")
    IC_A32 = ('11111', "Conditions have improved and are no longer expected to meet alert criteria.")

class InternationalLibraryB(EWMEnum):
    IC_B01 = ('00000', "reserved")
    IC_B02 = ('00001', "Check with the weather services and local authorities for additional information.")
    IC_B03 = ('00010', "Find out the location of the information points set up by the authorities on official channels (radio, internet, TV, social networks...).")
    IC_B04 = ('00011', "Sensitive or vulnerable people should not go out unless they must.")
    IC_B05 = ('00100', "Rescue operation under process by security forces and emergency services. Avoid moving to facilitate security and emergency actions.")
    IC_B06 = ('00101', "Protect the most vulnerable and hear from your loved ones. Be aware of their special needs and support, as required. If you notice distressed or vulnerable persons, call the emergency services. Provide first aid if necessary but do not put yourself in any danger.")
    IC_B07 = ('00110', "Pay attention to announcements made by the police, fire brigade and by officials.")
    IC_B08 = ('00111', "Stay aware, keep listening to official instructions broadcast on the radio, television, websites and social networks pages.")
    IC_B09 = ('01000', "If you need help leaving your home, call the emergency services.")
    IC_B10 = ('01001', "Only make phone calls in serious emergencies to avoid overloading the mobile network.")
    IC_B11 = ('01010', "Extreme intensity weather phenomena expected. The weather is very dangerous and implies high level of threat to health, even life hazard. BE AWARE and keep up to date with the latest weather forecast.")
    IC_B12 = ('01011', "Severe weather expected. BE PREPARED. Take precautions and keep up to date with the latest weather forecast. Severe damages to people and properties may occur, especially to those vulnerable or in exposed areas.")
    IC_B13 = ('01100', "Moderate intensity weather phenomena expected. BE AWARE, keep up to date with the latest weather forecast. Moderate damages to people and properties may occur, especially to those vulnerable or in exposed areas.")
    IC_B14 = ('01101', "BE PREPARED to protect yourself and your property. Flooding of properties and transport networks is expected. Disruption to power, communications and water supplies are possible. Evacuation may be required. Dangerous driving conditions due to reduced visibility and aquaplaning.")
    IC_B15 = ('01110', "Do not go near or in flooded waters. Do not walk or drive on a submerged road. Flood waves may surprise you, the river bank may collapse or you could be sucked in a manhole or hit by a floating debris. Keep drains and shafts clear so that the water can drain away. Secure and/or move assets away from vulnerable area (car along the river, basements).")
    IC_B16 = ('01111', "Take shelter in the most resistant part of a permanent building, a municipal shelter if possible, and keep away from windows. BE AWARE of the “eye of the storm”, the calm area in its centre. It will be followed by an inversion and the strengthening of winds. Do not go outside and do not use your car. Wait until the alert is over.")
    IC_B17 = ('10000', "TAKE PRECAUTIONS, High temperatures are expected. Protect yourself from the heat and avoid physical and sports activities. Wet your body several times a day. Drink plenty of water and eat light food.")
    IC_B18 = ('10001', "Forest fire danger. Under these conditions fires may develop and spread rapidly resulting in damage to property and possible loss of human and/or animal life. Do not throw away any burning cigarettes or matches to the environment. Do not make a fire outdoors. Do not light any fireworks. Do not barbeque in open places. Vegetation is easily ignited and large areas may be affected. Follow the instructions from the local authorities.")
    IC_B19 = ('10010', "Risks of fire. Use permanent fireplaces when barbecuing. Make sure your fire is completely extinguished before you leave. Only light fireworks with the permission of the municipality, keep a safe distance from the forest and have water to hand.")
    IC_B20 = ('10011', "Keep as far away as possible from coastal areas, beaches and rivers. Get immediately to the highest ground possible and wait until the alert is over. If you are in danger of being overtaken by waves, climb onto a roof or up a solid tree, or cling on to a floating object carried along by the water.")
    IC_B21 = ('10100', "Do not go to sea and keep as far away as possible from the coast and wait until the alert is over. If you are at sea, don’t return to port. Keep away from the coast. Waves are much less dangerous out at sea.")
    IC_B22 = ('10101', "Leave the affected area immediately and seek higher ground or move to higher parts of the building. Listen to radio or media for directions and information.")
    IC_B23 = ('10110', "Indoors: during the quake, take shelter near a wall or a solid piece of furniture. Outside: during the quake, keep away from anything that might collapse. In a car: during the quake, stop as far away from buildings as you can. After, be prepared for aftershocks. If you are indoor, leave by the stairs.")
    IC_B24 = ('10111', "Leave the impact site immediately and cover your mouth and nose with improvised respiratory protection (cloth, garment, surgical mask). This protects you from dust, but not from gaseous hazardous substances. Seek out a building. Move wherever possible at a right angle to the wind direction as this is the quickest way to leave the danger zone with a possible cloud of hazardous substances.")
    IC_B25 = ('11000', "Switch off the ventilation and air conditioning systems. Close all windows, doors and shutters. Cover your mouth and nose and breathe through a facemask or an improvised respiratory protection (cloth, garment, surgical mask) if the air is filled with smoke and ashes")
    IC_B26 = ('11001', "Have iodine tablets ready. DO NOT take the iodine tablets now. If this becomes necessary, we will inform you in good time.")
    IC_B27 = ('11010', "Take the iodine tablets NOW according to the package insert.")
    IC_B28 = ('11011', "Avoid watering your plants during the hottest hours, avoid using water for secondary uses such as washing your car.")
    IC_B29 = ('11100', "Seek shelter if you cannot leave the area immediately.")
    IC_B30 = ('11101', "reserved")
    IC_B31 = ('11110', "reserved")
    IC_B32 = ('11111', "This replaces the warning previously in effect for this area.")

class InternationalLibraryC(EWMEnum):
    # Instructions for the secondary ellipse
    IC_C01 = ('00000', "reserved")
    IC_C02 = ('00001', "Prepare for evacuation. Take only the essentials with you, especially ID cards, passport, credit cards and cash. Evacuate only after the instruction of the emergency authorities.")
    IC_C03 = ('00010', "Prepare emergency food and relief material: Check and restock your equipment and supplies of water, food, medicine, cash and batteries.")
    IC_C04 = ('00011', "Be prepared to protect yourself and your property. Flooding of properties and transport networks is expected. Disruption to power, communications and water supplies are possible. Evacuation may be required. Dangerous driving conditions due to reduced visibility and aquaplaning.")
    IC_C05 = ('00100', "Have iodine tablets ready. DO NOT take the iodine tablets now. If this becomes necessary, we will inform you in good time.")
    IC_C06 = ('00101', "Keep your smartphone charged to be able to receive further instructions and information")
    IC_C07 = ('00110', "Avoid using lifts.")
    IC_C08 = ('00111', "Avoid the danger area.")
    IC_C09 = ('01000', "Avoid driving.")
    IC_C10 = ('01001', "Rescue operation under process by security forces and emergency services. Avoid moving to facilitate security and emergency actions.")
    IC_C11 = ('01010', "Check with the weather services and local authorities for additional information.")
    IC_C12 = ('01011', "Find out the location of the information points set up by the authorities on official channels (radio, internet, TV, social networks...).")
    IC_C13 = ('01100', "Sensitive or vulnerable people should not go out unless they must.")
    IC_C14 = ('01101', "Protect the most vulnerable and hear from your loved ones. Be aware of their special needs and support, as required. If you notice distressed or vulnerable persons, contact the emergency services. Provide first aid if necessary but do not put yourself in any danger.")
    IC_C15 = ('01110', "Pay attention to announcements made by the police, fire brigade and by officials.")
    IC_C16 = ('01111', "Stay aware, keep listening to official instructions broadcast on the radio, television, websites and social networks pages.")
    IC_C17 = ('10000', "Only make phone calls in serious emergencies to avoid overloading the mobile network.")
    IC_C31 = ('11110', "This is only a test. You do not have to take any action or to adopt any particular sheltering behaviour.")
    IC_C32 = ('11111', "Conditions have improved and are no longer expected to meet alert criteria.")
    RESERVED = ('reserved', "reserved")

class SpecificSettings(EWMEnum):
    REFINED_ELLIPSE = ('00', 'Improved resolution of main ellipse')
    HAZARD_CENTRE = ('01', 'Position of the centre of the hazard')
    SECONDARY_ELLIPSE = ('10', 'Secondary ellipse definition')
    HAZARD_DETAILS = ('11', 'Quantitative and detailed information related to the hazard')

######################################################################
# Details of the hazard (CAMF B4). First list the detail values, then 
# link with the names and the number of bits in the CAMF B4 field. Then
# the order of the details for each hazard.

D1_MAGNITUDE = ('1.0-1.9 Micro', '2.0-2.9 Minor', '3.0-3.9 Minor', '4.0-4.9 Light', '5.0-5.9 Moderate', '6.0-6.9 Strong', '7.0-7.9 Major', '8.0-8.9 Great', '9.0 and greater Great')
D2_SEISMIC_COEFFICIENT = ('2', '3', '4', '5 weak', '5 strong', '6 weak', '6 strong', '7')
D3_EPICENTRE_AZIMUTH = tuple(i * 22.5 for i in range(16))
D4_EPICENTRE_DISTANCE = (0.25, 0.5, 0.75, 1, 2, 3, 5, 10, 20, 30, 40, 50, 70, 100, 150, 200)
D5_WAVE_HEIGHT = ('H <= 0.5', '0.5 < H <= 1.0', '1.0 < H <= 1.5', '1.5 < H <= 2.0', '2.0 < H <= 3.0', '3.0 < H <= 5.0', '5.0 < H <= 10.0', 'H > 10.0')
D6_TEMPERATURE = ('T <= -30', '-30 < T <= -25', '-25 < T <= -20', '-20 < T <= -15', '-15 < T <= -10', '-10 < T <= -5', '-5 < T <= 0', '0 < T <= 5', '5 < T <= 10', '10 < T <= 15', '15 < T <= 20', '20 < T <= 25', '25 < T <= 30', '30 < T <= 35', '35 < T <= 45', 'T > 45')
D7_HURRICANE = ('Category 1/5', 'Category 2/5', 'Category 3/5', 'Category 4/5', 'Category 5/5')
D8_WIND_SPEED = (
    'Beaufort 0. 0 km/h < v < 1 km/h - Calm', 'Beaufort 1. 1 km/h < v < 5 km/h - Light Air', 'Beaufort 2. 6 km/h < v < 11 km/h - Light Breeze',
    'Beaufort 3. 12 km/h < v < 19 km/h - Gentle Breeze', 'Beaufort 4. 20 km/h < v < 30 km/h - Moderate Breeze', 'Beaufort 5. 31 km/h < v < 39 km/h - Fresh Breeze',
    'Beaufort 6. 40 km/h < v < 50 km/h - Strong Breeze', 'Beaufort 7. 51 km/h < v < 61 km/h - Near Gale', 'Beaufort 8. 62 km/h < v < 74 km/h - Gale',
    'Beaufort 9. 75 km/h < v < 88 km/h - Strong Gale', 'Beaufort 10. 89 km/h < v < 102 km/h - Storm', 'Beaufort 11. 103 km/h < v < 117 km/h - Violent Storm',
    'Beaufort 12. v > 118 km/h - Hurricane')
D9_RAINFALL = ('p <= 2.5', '2.5 < p <= 7.5', '7.5 < p <= 10', '10 < p <= 20', '20 < p <= 30', '30 < p <= 50', '50 < p <= 80', '80 < p')
D10_DAMAGE = (
    'Category 1 - Very dangerous winds will produce some damage. Scale 1 and Intensity 1', 'Category 2 - Extremely dangerous winds will cause extensive damage. Scale 1 and Intensity 2',
    'Category 3 - Devastating damage will occur. Scale 1 and Intensity 3', 'Category 4 - Catastrophic damage will occur. Scale 2 and Intensity 1',
    'Category 5 - Catastrophic damage will occur. Scale 2 and Intensity 2', 'Category 5 - Catastrophic damage will occur. Scale 3 and Intensity 3')
D11_TORNADO_PROBABILITY = ('Non-Threatening', 'Very Low', 'Low', 'Moderate', 'High', 'Extreme')
D12_HAIL = (
    'H0 Hard hail. Typical hail diameter of 5 mm', 'H1 Potentially damaging. Typical hail diameter of 5-15 mm', 'H2 Significant. Typical hail diameter of 10-20 mm',
    'H3 Severe. Typical hail diameter of 20-30 mm', 'H4 Severe. Typical hail diameter of 25-40 mm', 'H5 Destructive. Typical hail diameter of 30-50 mm',
    'H6 Destructive. Typical hail diameter of 40-60 mm', 'H7 Destructive. Typical hail diameter of 50-75 mm', 'H8 Destructive. Typical hail diameter of 60-90 mm',
    'H9 Super Hailstorms. Typical hail diameter of 75-100 mm', 'H10 Super Hailstorms. Typical hail diameter > 100 mm')
D13_VISIBILITY = (
    'Dense fog: visibility < 20 m', 'Thick fog: 20 m < visibility < 200 m', 'Moderate fog: 200 m < visibility < 500 m', 'Light fog: 500 m < visibility < 1000 m',
    'Thin fog: 1 km < visibility < 2 km', 'Haze: 2 km < visibility < 4 km', 'Light haze: 4 km < visibility < 10 km', 'Clear: 10 km < visibility < 20 km',
    'Very clear: 20 km < visibility < 50 km', 'Exceptionally clear: visibility > 50 km')
D14_SNOW_DEPTH = tuple(f'{i * 20} < daily snow depth <= {(i + 1) * 20}' for i in range(30)) + ('daily snow depth > 600',)
D15_FLOOD = ('Minor Flooding', 'Moderate Flooding', 'Major Flooding', 'Record Flooding')
D16_LIGHTNING = (
    'LAL 1 - No thunderstorms', 'LAL 2 - Isolated thunderstorms', 'LAL 3 - Widely scattered thunderstorms', 'LAL 4 - Scattered thunderstorms',
    'LAL 5 - Numerous thunderstorms', 'LAL 6 - Dry lightning')
D17_FOG = ('Level 1 of 5: Slight fog or Mist', 'Level 2 of 5: Slight fog', 'Level 3 of 5: Moderate fog', 'Level 4 of 5: Moderate fog', 'Level 5 of 5: Thick fog')
D18_DROUGHT = ('D1 - Moderate Drought', 'D2 - Severe Drought', 'D3 - Extreme Drought', 'D4 - Exceptional Drought')
D19_AVALANCHE = ('1 - Low', '2 - Moderate', '3 - Considerable', '4 - High', '5 - Very high')
D20_ASH_FALL = ('Less than 1 mm ash thickness', '1-5 mm ash thickness', '5-100 mm ash thickness', '100-300 mm ash thickness', '> 300 mm ash thickness')
D21_GEOMAGNETIC = ('G1 - Minor', 'G2 - Moderate', 'G3 - Strong', 'G4 - Severe', 'G5 - Extreme')
D22_TERRORISM = ('Very low threat level', 'Low threat level', 'Medium threat level', 'High threat level', 'Critical threat level')
D23_FIRE = ('Danger level 1/5 (low or none danger)', 'Danger level 2/5 (moderate danger)', 'Danger level 3/5 (considerable danger)', 'Danger level 4/5 (high danger)', 'Danger level 5/5 (very high danger)')
D24_WATER = ('Excellent water quality', 'Good water quality', 'Poor water quality', 'Very poor water quality', 'Suitable for drinking purposes', 'Unsuitable for drinking purpose')
D25_UV_INDEX = (
    'Index 0 - 2 Low', 'Index 3/11 Moderate', 'Index 4/11 Moderate', 'Index 5/11 High', 'Index 6/11 High', 'Index 7/11 High', 'Index 8/11 Very high',
    'Index 9/11 Very high', 'Index 10/11 Extreme', 'Index 11/11 Extreme')
D26_CASES = (
    '0-9', '10-20', '21-50', '51-70', '71-100', '101-125', '126-150', '151-175', '176-200', '201-250', '251-300', '301-350', '351-400', '401-450', '451-500',
    '501-750', '751-1000', '> 1000', '> 2000', '> 3000', '> 5000')
D27_NOISE = (
    '40 < dB <= 45', '45 < dB <= 50', '50 < dB <= 60', '60 < dB <= 70', '70 < dB <= 80 (loud)', '80 < dB <= 90 (very loud)', '90 < dB <= 100 (very loud)',
    '100 < dB <= 110 (very loud)', '110 < dB <= 120 (extremely loud)', '120 < dB <= 130 (extremely loud)', '130 < dB <= 140 (threshold of pain)', 'dB > 140 (pain)')
D28_AIR_QUALITY = (
    'Index value 0 - 50. Good', 'Index value 51 - 100. Moderate', 'Index 101 - 150. Unhealthy for sensitive groups', 'Index 151 - 200. Unhealthy',
    'Index 201 - 300. Very unhealthy', 'Index 301 - 500. Hazardous')
D29_OUTAGE = (
    '0 < duration < 30 min', '30 min <= duration < 45 min', '45 min <= duration < 1 h', '1 h <= duration < 1h 30min', '1h 30min <= duration < 2 h',
    '2 h <= duration < 3 h', '3 h <= duration < 4 h', '4 h <= duration < 5 h', '5 h <= duration < 10 h', '10 h <= duration < 24 h', '24 h <= duration < 2 days',
    '2 days <= duration < 7 days', '7 days <= duration', 'Unknown')
D30_NUCLEAR = (
    'Unknown', 'Level 0/7. Deviation', 'Level 1/7. Anomaly', 'Level 2/7. Incident', 'Level 3/7. Serious incident', 'Level 4/7. Accident with local consequences',
    'Level 5/7. Accident with wider consequences', 'Level 6/7. Serious accident', 'Level 7/7. Major accident')
D31_CHEMICAL = (
    'Explosives', 'Flammable gases', 'Flammable aerosols and aerosols', 'Oxidizing gases', 'Gases under pressure', 'Flammable liquids', 'Flammable solids',
    'Self-reactive substance/mixture', 'Pyrophoric liquids', 'Pyrophoric solids', 'Self-heating substance/mixture', 'Water-reactive - emits flammable gases',
    'Oxidising liquids', 'Oxidising solids', 'Organic peroxides', 'Corrosive to metals')
D32_BIOHAZARD_LEVEL = ('Biohazard Level 1/4', 'Biohazard Level 2/4', 'Biohazard Level 3/4', 'Biohazard Level 4/4')
D33_BIOHAZARD_TYPE = ('Biological agents', 'Biotoxins', 'Blood and blood products', 'Environmental specimens')
D34_EXPLOSIVE = ('PE1 - Mass explosion hazard', 'PE2 - Serious projectile hazard', 'PE3 - Fire hazard and either a minor blast hazard or a minor projection hazard', 'PE4 - Fire or slight explosion hazard')
D35_INFECTION = (
    'Anthrax', 'Avian influenza in humans', 'Botulism', 'Brucellosis', 'Campylobacteriosis', 'Chikungunya virus disease', 'Chlamydia infections', 'Cholera', 'COVID-19',
    'Creutzfeldt - Jakob Disease-variant (vCJD)', 'Cryptosporidiosis', 'Dengue', 'Diphtheria', 'Echinococcosis', 'Giardiasis', 'Gonorrhoea', 'Hepatitis A', 'Hepatitis B',
    'Hepatitis C', 'HIV infection and AIDS', 'Infections with haemophilus influenza group B', 'Influenza including Influenza A(H1N1)', 'Invasive meningococcal disease',
    'Invasive pneumococcal disease', "Legionnaries' disease", 'Leptospirosis', 'Listeriosis', 'Lyme neuroborreliosis', 'Malaria', 'Measles',
    'Meningoccocal disease, invasive', 'Mumps', 'Pertussis', 'Plague', 'Pneumoccocal invasive diseases', 'Poliomyelitis', 'Q fever', 'Rabies', 'Rubella',
    'Rubella, congenital', 'Salmonellosis', 'Severe Acute Respiratory Syndrome (SARS)', 'Shiga toxin /verocytotoxin -producing Escherichia coli (STEC/VTEC)',
    'Shigellosis', 'Smallpox', 'Syphilis', 'Syphilis, congenital', 'Tetanus', 'Tick-borne encephalitis', 'Toxoplasmosis, congenital', 'Trichinellosis', 'Tuberculosis',
    'Tularaemia', 'Typhoid and paratyphoid fevers', 'Viral haemorrhagic fevers', 'West Nile virus infection', 'Yellow fever', 'Yersinosis', 'Zika virus disease',
    'Zika virus disease, congenital', 'Nosocomial infections', 'Antimicrobial resistance', 'unidentified infection')
D36_TYPHOON = ('Scale 1 and Intensity 1', 'Scale 1 and Intensity 2', 'Scale 1 and Intensity 3', 'Scale 2 and Intensity 1', 'Scale 2 and Intensity 2')

# Fields of the hazard details: (key, name, number of bits, table)
_MAGNITUDE = ('magnitude', 'Magnitude on Richter Scale', 4, D1_MAGNITUDE)
_SEISMIC_COEFFICIENT = ('seismic_coefficient', 'Seismic Coefficient', 3, D2_SEISMIC_COEFFICIENT)
_EPICENTRE_AZIMUTH = ('epicentre_azimuth', 'Azimuth to Epicentre [deg]', 4, D3_EPICENTRE_AZIMUTH)
_EPICENTRE_DISTANCE = ('epicentre_distance', 'Distance to Epicentre [semi-major axes]', 4, D4_EPICENTRE_DISTANCE)
_WAVE = ('wave_height', 'Wave Height [m]', 3, D5_WAVE_HEIGHT)
_TEMPERATURE = ('temperature', 'Temperature [C]', 4, D6_TEMPERATURE)
_HURRICANE = ('hurricane', 'Hurricane Category', 3, D7_HURRICANE)
_WIND = ('wind_speed', 'Wind Speed', 4, D8_WIND_SPEED)
_RAINFALL = ('rainfall', 'Rainfall [mm/h]', 3, D9_RAINFALL)
_DAMAGE = ('damage', 'Damage Category', 3, D10_DAMAGE)
_TORNADO = ('tornado_probability', 'Tornado Probability', 3, D11_TORNADO_PROBABILITY)
_HAIL = ('hail', 'Hail Scale', 4, D12_HAIL)
_VISIBILITY = ('visibility', 'Visibility', 4, D13_VISIBILITY)
_SNOW_DEPTH = ('snow_depth', 'Snow Depth [cm]', 5, D14_SNOW_DEPTH)
_FLOOD = ('flood', 'Flood Severity', 2, D15_FLOOD)
_LIGHTNING = ('lightning', 'Lightning Intensity', 3, D16_LIGHTNING)
_FOG = ('fog', 'Fog Level', 3, D17_FOG)
_DROUGHT = ('drought', 'Drought Level', 2, D18_DROUGHT)
_AVALANCHE = ('avalanche', 'Avalanche Warning Level', 3, D19_AVALANCHE)
_ASH_FALL = ('ash_fall', 'Ash Fall Amount', 3, D20_ASH_FALL)
_GEOMAGNETIC = ('geomagnetic', 'Geomagnetic Scale', 3, D21_GEOMAGNETIC)
_TERRORISM = ('terrorism', 'Terrorism Threat Level', 3, D22_TERRORISM)
_FIRE = ('fire_risk', 'Fire Risk Level', 3, D23_FIRE)
_WATER = ('water_quality', 'Water Quality', 3, D24_WATER)
_UV_INDEX = ('uv_index', 'UV Index', 4, D25_UV_INDEX)
_CASES = ('cases', 'Cases per 100 000 inhabitants', 5, D26_CASES)
_NOISE = ('noise', 'Noise Range', 4, D27_NOISE)
_AIR_QUALITY = ('air_quality', 'Air Quality Index', 3, D28_AIR_QUALITY)
_OUTAGE = ('outage_duration', 'Outage Estimated Duration', 5, D29_OUTAGE)
_NUCLEAR = ('nuclear_event', 'Nuclear Event Scale', 4, D30_NUCLEAR)
_CHEMICAL = ('chemical', 'Chemical Hazard Classification', 4, D31_CHEMICAL)
_BIOHAZARD_LEVEL = ('biohazard_level', 'Biohazard Level', 2, D32_BIOHAZARD_LEVEL)
_BIOHAZARD_TYPE = ('biohazard_type', 'Biohazard Type', 2, D33_BIOHAZARD_TYPE)
_EXPLOSIVE = ('explosive', 'Explosive Hazard Type', 2, D34_EXPLOSIVE)
_INFECTION_TYPE = ('infection_type', 'Infection Type', 6, D35_INFECTION)
_TYPHOON = ('typhoon', 'Typhoon Category', 3, D36_TYPHOON)

# Fields transmitted for each hazard, in order
HAZARD_DETAILS = {
    Hazard.GEO_EARTHQUAKE: (_MAGNITUDE, _SEISMIC_COEFFICIENT, _EPICENTRE_AZIMUTH, _EPICENTRE_DISTANCE),
    Hazard.GEO_TSUNAMI: (_WAVE,),
    Hazard.GEO_TIDAL_WAVE: (_WAVE,),
    Hazard.MET_COLD_WAVE: (_TEMPERATURE,),
    Hazard.MET_HEAT_WAVE: (_TEMPERATURE,),
    Hazard.MET_TROPICAL_CYCLONE_HURRICANE: (_HURRICANE, _WIND, _RAINFALL),
    Hazard.MET_TROPICAL_CYCLONE_TYPHOON: (_TYPHOON, _WIND, _RAINFALL),
    Hazard.MET_TORNADO: (_WIND, _RAINFALL, _TORNADO),
    Hazard.MET_STORM_OR_THUNDERSTORM: (_WIND, _RAINFALL, _DAMAGE, _LIGHTNING),
    Hazard.MET_HAIL: (_HAIL,),
    Hazard.MET_RAINFALL: (_RAINFALL, _VISIBILITY),
    Hazard.MET_SNOWFALL: (_SNOW_DEPTH, _VISIBILITY),
    Hazard.MET_FLOOD: (_FLOOD,),
    Hazard.MET_LIGHTNING: (_LIGHTNING,),
    Hazard.MET_WIND_CHILL_FROST: (_WIND, _TEMPERATURE),
    Hazard.MET_DERECHO: (_WIND, _RAINFALL, _LIGHTNING, _TORNADO),
    Hazard.MET_FOG: (_FOG, _VISIBILITY),
    Hazard.MET_SNOW_STORM_BLIZZARD: (_VISIBILITY, _WIND),
    Hazard.MET_DROUGHT: (_DROUGHT,),
    Hazard.GEO_AVALANCHE_RISK: (_AVALANCHE,),
    Hazard.GEO_ASH_FALL: (_ASH_FALL,),
    Hazard.GEO_WIND_WAVE_STORM_SURGE: (_WIND, _WAVE),
    Hazard.GEO_GEOMAGNETIC_OR_SOLAR_STORM: (_GEOMAGNETIC,),
    Hazard.SECURITY_TERRORISM: (_TERRORISM,),
    Hazard.FIRE_FOREST_FIRE: (_FIRE,),
    Hazard.FIRE_RISK_OF_FIRE: (_FIRE,),
    Hazard.ENVIRONMENT_CONTAMINATED_DRINKING_WATER: (_WATER,),
    Hazard.ENVIRONMENT_MARINE_POLLUTION: (_WATER,),
    Hazard.ENVIRONMENT_RIVER_POLLUTION: (_WATER,),
    Hazard.ENVIRONMENT_UV_RADIATION: (_UV_INDEX,),
    Hazard.HEALTH_RISK_OF_INFECTION: (_CASES, _INFECTION_TYPE),
    Hazard.HEALTH_PANDEMIC: (_CASES, _INFECTION_TYPE),
    Hazard.ENVIRONMENT_NOISE_POLLUTION: (_NOISE,),
    Hazard.ENVIRONMENT_AIR_POLLUTION: (_AIR_QUALITY,),
    Hazard.INFRASTRUCTURE_GAS_SUPPLY_OUTAGE: (_OUTAGE,),
    Hazard.INFRASTRUCTURE_OUTAGE_OF_IT_SYSTEMS: (_OUTAGE,),
    Hazard.INFRASTRUCTURE_POWER_OUTAGE: (_OUTAGE,),
    Hazard.INFRASTRUCTURE_EMERGENCY_NUMBER_OUTAGE: (_OUTAGE,),
    Hazard.INFRASTRUCTURE_TELEPHONE_LINE_OUTAGE: (_OUTAGE,),
    Hazard.CBRNE_CHEMICAL_HAZARD: (_CHEMICAL,),
    Hazard.CBRNE_RADIOLOGICAL_HAZARD: (_NUCLEAR,),
    Hazard.CBRNE_NUCLEAR_HAZARD: (_NUCLEAR,),
    Hazard.CBRNE_NUCLEAR_POWER_STATION_ACCIDENT: (_NUCLEAR,),
    Hazard.CBRNE_BIOLOGICAL_HAZARD: (_BIOHAZARD_LEVEL, _BIOHAZARD_TYPE),
    Hazard.CBRNE_EXPLOSIVE_HAZARD: (_EXPLOSIVE,),
}
