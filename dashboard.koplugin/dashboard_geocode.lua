--[[--
按名字查经纬度（「自定义城市」用）

只做一件事：用户输入一个城市名，问一次 Open-Meteo 的地理编码接口，把候选连同
经纬度交回给调用方。不缓存、不落盘、不参与日常天气刷新——只有主动点「添加城市」
时才会联网，避免后台悄悄发请求。

为什么用 Open-Meteo：免注册、免 Key，与看板降级天气源同一厂商；返回经纬度、
国家码、时区 IANA 名，正好是自定义城市需要的字段。和风的 geo 接口还要多配一个
Key，不值得为了这个入口让用户再申请一次。

失败一律返回 nil + 原因；「查得到但一条都没有」返回空表 + nil，让调用方区分
「网络/解析失败」和「没这个名字」，后者直接转手动输入坐标。

HTTP 范式照抄 dashboard_geo.lua：http.TIMEOUT 是模块级共享值，改完必须还原，
否则会把正在跑的天气请求超时也改掉。
--]]

local http = require("socket.http")
local ltn12 = require("ltn12")
local logger = require("logger")
local I18n = require("dashboard_i18n")

-- 用看板自己的词表：插件没有 .po 目录，_() 只会原样返回中文
local T = I18n.T

local M = {}

-- 10 条够覆盖同名城市；language=zh 让国内城市返回中文名（英文界面暂无独立
-- 英文字段，先原样显示，用户手动录入时可自己写英文名）
local URL = "https://geocoding-api.open-meteo.com/v1/search?name=%s&count=10&language=zh&format=json"

--- 城市名可能含中文、空格、逗号，逐字节做百分号编码
local function url_encode(s)
    return (tostring(s or ""):gsub("([^%w%.%-_~])", function(c)
        return string.format("%%%02X", string.byte(c))
    end))
end

--- 发一次 GET。成功返回响应体，失败返回 nil + 原因。
local function http_get(url)
    local sink = {}
    local prev = http.TIMEOUT
    http.TIMEOUT = 8
    local ok, res, code = pcall(function()
        return http.request{
            url = url,
            method = "GET",
            sink = ltn12.sink.table(sink),
        }
    end)
    http.TIMEOUT = prev
    if not ok then
        logger.warn("dashboard: 地理编码请求异常", tostring(res))
        return nil, tostring(res)
    end
    if res ~= 1 then
        logger.warn("dashboard: 地理编码请求失败, http code =", tostring(code))
        return nil, string.format(T("网络请求失败（%s）"), tostring(code or "?"))
    end
    return table.concat(sink)
end

--- 按名字查候选。
--- @param name string 用户输入的名字（中英文均可）
--- @return table|nil 候选数组，每项 { name, en, country, admin1, lat, lon, tz, global }
--- @return string|nil 失败原因；空结果时第二返回值为 nil
function M.search(name)
    local body, err = http_get(string.format(URL, url_encode(name)))
    if not body then return nil, err end

    local JSON = require("json")
    local ok, data = pcall(JSON.decode, body)
    if not ok or type(data) ~= "table" then
        return nil, T("返回内容无法解析")
    end

    local results = data.results
    if type(results) ~= "table" then return {} end

    local out = {}
    for _, r in ipairs(results) do
        local lat, lon = tonumber(r.latitude), tonumber(r.longitude)
        if lat and lon then
            -- country_code 优先；老接口/个别记录缺它时退回国家名判断
            local cc = r.country_code
            local is_cn = (cc == "CN")
                or (not cc and (r.country == "中国" or r.country == "China"))
            out[#out + 1] = {
                name = r.name or name,
                en = r.name or name,
                country = r.country,
                admin1 = r.admin1,
                lat = lat,
                lon = lon,
                tz = r.timezone,
                -- 海外走 Open-Meteo：和风的 AQI 只覆盖国内站点
                global = not is_cn,
            }
        end
    end
    return out
end

return M
