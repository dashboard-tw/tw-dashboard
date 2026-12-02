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

    def __str__(self) -> str:
        return self.value


__all__ = ("County",)