return {
    -- IMPORTANT: keep this `name` field BEFORE `fullname`.
    -- AppStore's archive detector reads the plugin name with a loose pattern
    -- that would otherwise match the text inside `fullname` and mistake this
    -- plugin for a different one, refusing the install on a name collision.
    -- KOReader ignores this field (deprecated) and still shows `fullname`.
    name = "dashboard",
    fullname = "桌面看板",
    version = "3.21",
    description = "全屏显示时钟、公历日期、农历与节气、当日天气。适合越狱后的 Kindle 长期摆在桌面。",
}
