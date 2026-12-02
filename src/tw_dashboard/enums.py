from enum import Enum, unique


@unique
class County(str, Enum):
    """Taiwan city names"""

    TAIPEI_CITY = "臺北市"
    NEW_TAIPEI_CITY = "新北市"
    TAOYUAN_CITY = "桃園市"
    TAICHUNG_CITY = "臺中市"
    TAINAN_CITY = "臺南市"
    KAOHSIUNG_CITY = "高雄市"
    KEELUNG_CITY = "基隆市"
    HSINCHU_CITY = "新竹市"
    CHIAYI_CITY = "嘉義市"
    YILAN_COUNTY = "宜蘭縣"
    HSINCHU_COUNTY = "新竹縣"
    MIAOLI_COUNTY = "苗栗縣"
    CHANGHUA_COUNTY = "彰化縣"
    NANTOU_COUNTY = "南投縣"
    YUNLIN_COUNTY = "雲林縣"
    CHIAYI_COUNTY = "嘉義縣"
    PINGTUNG_COUNTY = "屏東縣"
    TAITUNG_COUNTY = "臺東縣"
    HUALIEN_COUNTY = "花蓮縣"
    PENGHU_COUNTY = "澎湖縣"
    KINMEN_COUNTY = "金門縣"
    LIENCHIANG_COUNTY = "連江縣"

    @property
    def code(self) -> str:
        """Ministry of the Interior county code used by the API"""
        return {
            County.TAIPEI_CITY: "63000",
            County.NEW_TAIPEI_CITY: "65000",
            County.TAOYUAN_CITY: "68000",
            County.TAICHUNG_CITY: "66000",
            County.TAINAN_CITY: "67000",
            County.KAOHSIUNG_CITY: "64000",
            County.KEELUNG_CITY: "10017",
            County.HSINCHU_CITY: "10018",
            County.CHIAYI_CITY: "10020",
            County.YILAN_COUNTY: "10002",
            County.HSINCHU_COUNTY: "10004",
            County.MIAOLI_COUNTY: "10005",
            County.CHANGHUA_COUNTY: "10007",
            County.NANTOU_COUNTY: "10008",
            County.YUNLIN_COUNTY: "10009",
            County.CHIAYI_COUNTY: "10010",
            County.PINGTUNG_COUNTY: "10013",
            County.TAITUNG_COUNTY: "10014",
            County.HUALIEN_COUNTY: "10015",
            County.PENGHU_COUNTY: "10016",
            County.KINMEN_COUNTY: "09020",
            County.LIENCHIANG_COUNTY: "09007",
        }[self]

    def __str__(self) -> str:
        return self.value


__all__ = ("County",)