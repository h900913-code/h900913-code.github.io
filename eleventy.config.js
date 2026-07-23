module.exports = function (eleventyConfig) {
  // Passthrough copy for static assets
  eleventyConfig.addPassthroughCopy("src/assets");

  // Add a filter to get the corresponding page URL in another language
  eleventyConfig.addFilter("otherLangUrl", function (url, currentLang) {
    if (currentLang === "ko") {
      return url.replace(/^\/ko\//, "/en/");
    } else {
      return url.replace(/^\/en\//, "/ko/");
    }
  });

  // Add a filter for date formatting
  eleventyConfig.addFilter("dateFormat", function (date, lang) {
    if (!date) return "";
    const d = new Date(date);
    if (lang === "ko") {
      return `${d.getFullYear()}년 ${d.getMonth() + 1}월`;
    }
    const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
      "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    return `${months[d.getMonth()]} ${d.getFullYear()}`;
  });

  // cv.json의 "YYYY-MM" 문자열을 언어별 표기로 (SSoT 렌더용)
  eleventyConfig.addFilter("cvDate", function (s, lang) {
    if (!s) return "";
    const parts = String(s).split("-");
    const y = parts[0];
    const m = parts.length > 1 ? parseInt(parts[1], 10) : 0;
    if (lang === "ko") return m ? `${y}년 ${m}월` : `${y}년`;
    const months = ["", "Jan.", "Feb.", "Mar.", "Apr.", "May", "Jun.",
      "Jul.", "Aug.", "Sep.", "Oct.", "Nov.", "Dec."];
    return m ? `${months[m]} ${y}` : y;
  });

  // "**이름**" 마크다운 강조를 <strong>으로 (SSoT authors 렌더용)
  eleventyConfig.addFilter("mdBold", function (s) {
    if (!s) return "";
    return String(s).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  });

  // 저자 문자열 끝의 마침표 제거(뒤에 ". "를 붙일 때 이중 마침표 방지).
  // mdBold 뒤에 적용하므로 끝의 "</strong>"도 함께 고려한다.
  eleventyConfig.addFilter("rtrimDot", function (s) {
    if (!s) return "";
    return String(s).replace(/\.(\s*<\/strong>)?(\s*)$/, "$1$2");
  });

  // role(first/co/other)로 필터
  eleventyConfig.addFilter("byRole", function (arr, role) {
    return (arr || []).filter(function (x) { return x.role === role; });
  });

  // date("YYYY-MM") 내림차순(최신 먼저) 정렬 — 원본 배열은 보존
  eleventyConfig.addFilter("sortByDateDesc", function (arr) {
    return [].concat(arr || []).sort(function (a, b) {
      return String(b.date || "").localeCompare(String(a.date || ""));
    });
  });

  return {
    dir: {
      input: "src",
      output: "_site",
      includes: "_includes",
      data: "_data",
    },
    templateFormats: ["md", "njk", "html"],
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk",
  };
};
