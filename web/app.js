// 假设接口地址
const BASE_URL = "http://127.0.0.1:5000";

/**
 * 获取生日密码解析
 * @param {string} birthdate - 格式：YYYY-MM-DD
 */
async function getBirthdayPassword(birthdate) {
  try {
    const response = await fetch(
      `${BASE_URL}/api/birthday_password?birthdate=${encodeURIComponent(birthdate)}`
    );

    if (!response.ok) {
      throw new Error("接口请求失败");
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error("获取生日密码失败：", error);
    return null;
  }
}

// 年度运势
async function getYearlyFortune(birthdate, year) {
  const res = await fetch(`${BASE_URL}/api/birthday_yearly?birthdate=${encodeURIComponent(birthdate)}&year=${year}`);
  return res.ok ? await res.json() : null;
}

// 配对
async function getMatch(date1, date2) {
  const res = await fetch(`${BASE_URL}/api/birthday_match?date1=${encodeURIComponent(date1)}&date2=${encodeURIComponent(date2)}`);
  return res.ok ? await res.json() : null;
}