const API_BASE = "http://127.0.0.1:8001";

function getArticleId() {
  const params = new URLSearchParams(window.location.search);
  return params.get("id");
}

function formatDate(iso) {
  if (!iso) return "";
  const d = new Date(iso);
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, "0");
  const day = String(d.getDate()).padStart(2, "0");
  return `${y}-${m}-${day}`;
}

async function loadArticle() {
  const id = getArticleId();
  if (!id) {
    document.getElementById("articleTitle").innerText = "缺少文章 ID";
    return;
  }

  try {
    const res = await fetch(`${API_BASE}/api/news/${id}`);
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
    }
    const article = await res.json();

    document.getElementById("articleTitle").innerText = article.title || "";
    document.getElementById("articleImage").src = article.image_url || "";
    document.getElementById("articleImage").alt = article.title || "";
    
    const metaText = [
      article.source || "",
      formatDate(article.published_at),
      `阅读 ${article.read_minutes || 5} 分钟`
    ].filter(Boolean).join(" · ");
    document.getElementById("articleMeta").innerText = metaText;

    // ✅ 优先显示全文 content，否则 fallback summary
    document.getElementById("articleBody").innerText =
      article.content || article.summary || "暂无内容";

    if (article.url) {
      document.getElementById("articleLink").href = article.url;
      document.getElementById("articleLink").style.display = "inline-block";
    } else {
      document.getElementById("articleLink").style.display = "none";
    }
  } catch (err) {
    console.error("加载文章失败:", err);
    document.getElementById("articleTitle").innerText = "加载失败";
    document.getElementById("articleBody").innerText = `错误: ${err.message}`;
  }
}

loadArticle();

