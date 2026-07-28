from enum import Enum


# ==========================================
# Farmer Enums
# ==========================================

class Gender(str, Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"
    OTHER = "OTHER"


class PreferredLanguage(str, Enum):
    ENGLISH = "ENGLISH"
    TAMIL = "TAMIL"
    HINDI = "HINDI"


# ==========================================
# Farm Enums
# ==========================================

class OwnershipType(str, Enum):
    OWNED = "OWNED"
    LEASED = "LEASED"
    SHARED = "SHARED"


class AreaUnit(str, Enum):
    ACRE = "ACRE"
    HECTARE = "HECTARE"
    SQUARE_METER = "SQUARE_METER"


class SoilType(str, Enum):
    CLAY = "CLAY"
    LOAMY = "LOAMY"
    SANDY = "SANDY"
    SILTY = "SILTY"
    PEATY = "PEATY"
    CHALKY = "CHALKY"


class IrrigationType(str, Enum):
    DRIP = "DRIP"
    SPRINKLER = "SPRINKLER"
    FLOOD = "FLOOD"
    CANAL = "CANAL"
    RAINFED = "RAINFED"


class WaterSource(str, Enum):
    BOREWELL = "BOREWELL"
    RIVER = "RIVER"
    CANAL = "CANAL"
    POND = "POND"
    LAKE = "LAKE"
    RAINWATER = "RAINWATER"


# ==========================================
# Crop Enums
# ==========================================

class CropSeason(str, Enum):
    KHARIF = "KHARIF"
    RABI = "RABI"
    ZAID = "ZAID"
    PERENNIAL = "PERENNIAL"


class CropCategory(str, Enum):
    CEREAL = "CEREAL"
    PULSE = "PULSE"
    OILSEED = "OILSEED"
    VEGETABLE = "VEGETABLE"
    FRUIT = "FRUIT"
    SPICE = "SPICE"
    PLANTATION = "PLANTATION"
    FODDER = "FODDER"
    FLOWER = "FLOWER"
    MEDICINAL = "MEDICINAL"


class GrowthStage(str, Enum):
    SEED = "SEED"
    GERMINATION = "GERMINATION"
    VEGETATIVE = "VEGETATIVE"
    FLOWERING = "FLOWERING"
    FRUITING = "FRUITING"
    MATURITY = "MATURITY"
    HARVESTED = "HARVESTED"


class CropStatus(str, Enum):
    PLANNED = "PLANNED"
    SOWN = "SOWN"
    GROWING = "GROWING"
    READY_FOR_HARVEST = "READY_FOR_HARVEST"
    HARVESTED = "HARVESTED"
    FAILED = "FAILED"


class YieldUnit(str, Enum):
    KG = "KG"
    TON = "TON"
    QUINTAL = "QUINTAL"


class IrrigationFrequency(str, Enum):
    DAILY = "DAILY"
    EVERY_2_DAYS = "EVERY_2_DAYS"
    WEEKLY = "WEEKLY"
    AS_REQUIRED = "AS_REQUIRED"