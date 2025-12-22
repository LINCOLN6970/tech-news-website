// Tech News - Frontend Logic
document.addEventListener("DOMContentLoaded", () => {
  console.log("页面加载完成，开始初始化...");
  
  // 1) 汉堡菜单（保留你原逻辑）
  const hamburgerMenu = document.querySelector(".hamburger-menu");
  if (hamburgerMenu) {
    hamburgerMenu.addEventListener("click", () => {
      console.log("菜单被点击");
      // TODO: 你以后可以在这里实现移动端侧边栏
    });
  } else {
    console.warn("未找到汉堡菜单元素");
  }

  // 1.5) 平滑滚动（安全版：跳过 href="#" 这种情况）
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      const href = this.getAttribute('href');

      // 关键：href="#" 或 "#!" 这种不要处理，否则 querySelector 会报错
      if (!href || href === '#' || href === '#!') return;

      e.preventDefault();
      const target = document.querySelector(href);
      if (target) {
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    });
  });

  // 2) API 配置（后端跑在 8001）
  const API_BASE = "http://127.0.0.1:8001";
  const grid = document.getElementById("articlesGrid");
  
  if (!grid) {
    console.error("未找到 articlesGrid 元素！");
    return;
  }
  
  console.log("找到 articlesGrid 元素，准备加载新闻...");

  // 3) 页面状态
  let currentCategory = null;

  // 4) 小工具：安全的 HTML 转义（避免 XSS）
  const escapeHtml = (str) =>
    String(str)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#039;");

  const formatDate = (iso) => {
    const d = new Date(iso);
    // 简单格式：YYYY-MM-DD
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const day = String(d.getDate()).padStart(2, "0");
    return `${y}-${m}-${day}`;
  };

  // 5) 渲染：加载中 / 错误 / 空
  const renderLoading = () => {
    if (!grid) {
      console.error("renderLoading: grid 元素不存在！");
      return;
    }
    console.log("显示加载中...");
    grid.innerHTML = `<div style="grid-column: 1 / -1; color:#666; text-align: center; padding: 40px; font-size: 18px;">Loading...</div>`;
  };

  const renderError = (msg) => {
    if (!grid) return;
    grid.innerHTML = `<div style="grid-column: 1 / -1; color:#b00020; text-align: center; padding: 40px;">${escapeHtml(
      msg
    )}</div>`;
  };

  const renderEmpty = () => {
    if (!grid) return;
    grid.innerHTML = `<div style="grid-column: 1 / -1; color:#666; text-align: center; padding: 40px;">暂无新闻</div>`;
  };

  // 6) 渲染：新闻卡片（复用你现有 class，CSS 不用动）
  const renderArticles = (items) => {
    console.log("renderArticles 被调用，数据:", items);
    if (!grid) {
      console.error("renderArticles: grid 元素不存在！");
      return;
    }
    if (!items || items.length === 0) {
      console.log("没有数据，显示空状态");
      renderEmpty();
      return;
    }

    console.log(`准备渲染 ${items.length} 条新闻`);
    try {
      grid.innerHTML = items
        .map((n) => {
          return `
<article class="article-card">
  <div class="article-image-container">
    <img src="${escapeHtml(n.image_url)}" alt="${escapeHtml(
            n.title
          )}" class="article-image">
  </div>
  <div class="article-category">${escapeHtml(n.category)}</div>
  <h2 class="article-title">
    <a href="#" class="news-link" data-id="${n.id}">${escapeHtml(n.title)}</a>
  </h2>
  <p class="article-summary">${escapeHtml(n.summary)}</p>
  <div class="article-read-time">${n.read_minutes} 分钟阅读 · ${formatDate(
            n.published_at
          )}</div>
</article>`;
        })
        .join("");
      
      // 添加点击事件到新闻链接 - 跳转到详情页
      grid.querySelectorAll(".news-link").forEach(link => {
        link.addEventListener("click", (e) => {
          e.preventDefault();
          const newsId = parseInt(link.getAttribute("data-id"));
          if (newsId) {
            // ✅ 跳转到详情页
            window.location.href = `article.html?id=${newsId}`;
          }
        });
      });
      
      console.log("渲染完成！");
    } catch (err) {
      console.error("渲染出错:", err);
      renderError(`渲染失败：${err.message}`);
    }
  };

  // 7) 请求：从后端拉新闻
  const fetchNews = async ({ category } = {}) => {
    console.log("开始获取新闻，分类:", category || "全部");
    renderLoading();

    const url = new URL(`${API_BASE}/api/news`);
    if (category) url.searchParams.set("category", category);

    try {
      console.log("请求URL:", url.toString());
      const res = await fetch(url.toString());
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      console.log("获取到新闻数据:", data.length, "条");
      renderArticles(data);
    } catch (err) {
      console.error("获取新闻失败:", err);
      renderError(`加载失败：${err.message}`);
    }
  };

  // 8) 分类点击（导航栏里的 "科技/AI/创业..."）
  // 你 index.html 里这些链接是 <a href="#" class="nav-link">AI</a> 这种结构
  document.querySelectorAll(".main-nav .nav-link").forEach((a) => {
    a.addEventListener("click", (e) => {
      e.preventDefault();
      const text = (a.textContent || "").trim();

      // 你的后端 mock 分类目前是：AI / 科技 / 商业（你可以后端继续加）
      // 这里做一个简单映射：如果点了不在后端分类里，就不过滤，直接拉全部
      const allowed = new Set(["AI", "科技", "商业"]);
      currentCategory = allowed.has(text) ? text : null;

      fetchNews({ category: currentCategory });
    });
  });

  // 9) 新闻详情功能
  const modal = document.getElementById("newsModal");
  const modalClose = document.querySelector(".modal-close");
  const modalLoading = document.getElementById("modalLoading");
  const modalContent = document.getElementById("modalContent");

  // 关闭模态框
  if (modalClose) {
    modalClose.addEventListener("click", () => {
      modal.style.display = "none";
      document.body.style.overflow = ""; // 恢复滚动
    });
  }

  // 点击模态框外部关闭
  if (modal) {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) {
        modal.style.display = "none";
        document.body.style.overflow = "";
      }
    });
  }

  // ESC 键关闭
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && modal && modal.style.display !== "none") {
      modal.style.display = "none";
      document.body.style.overflow = "";
    }
  });

  // 显示新闻详情
  const showNewsDetail = async (newsId) => {
    if (!modal) return;
    
    modal.style.display = "block";
    document.body.style.overflow = "hidden"; // 禁止背景滚动
    modalLoading.style.display = "block";
    modalContent.style.display = "none";

    try {
      const res = await fetch(`${API_BASE}/api/news/${newsId}`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const news = await res.json();

      // 填充详情内容
      document.getElementById("modalImage").src = news.image_url;
      document.getElementById("modalImage").alt = news.title;
      document.getElementById("modalCategory").textContent = news.category;
      document.getElementById("modalTitle").textContent = news.title;
      document.getElementById("modalMeta").textContent = 
        `${news.read_minutes} 分钟阅读 · ${formatDate(news.published_at)}`;
      document.getElementById("modalSource").textContent = `来源：${news.source}`;
      
      // 显示内容：如果有全文就显示全文，否则显示摘要
      const modalSummary = document.getElementById("modalSummary");
      const modalContentText = document.getElementById("modalContentText");
      
      if (news.content) {
        // 有全文内容
        modalSummary.style.display = "none";
        modalContentText.style.display = "block";
        modalContentText.textContent = news.content;
      } else {
        // 只有摘要
        modalSummary.style.display = "block";
        modalSummary.textContent = news.summary;
        modalContentText.style.display = "none";
      }
      
      // 添加"阅读原文"按钮
      const modalReadMore = document.getElementById("modalReadMore");
      if (modalReadMore) {
        if (news.url) {
          modalReadMore.href = news.url;
          modalReadMore.target = "_blank";
          modalReadMore.style.display = "inline-block";
        } else {
          modalReadMore.style.display = "none";
        }
      }

      modalLoading.style.display = "none";
      modalContent.style.display = "block";
    } catch (err) {
      console.error("获取新闻详情失败:", err);
      modalLoading.innerHTML = `<div style="color: #b00020; text-align: center;">加载失败：${escapeHtml(err.message)}</div>`;
    }
  };

  // 10) 首次加载：拉全部新闻
  // 先显示一个测试消息，确保 JavaScript 执行了
  if (grid) {
    console.log("Grid 元素存在，准备加载新闻");
    grid.innerHTML = '<div style="grid-column: 1 / -1; padding: 20px; text-align: center; color: #666;">正在加载新闻...</div>';
  } else {
    console.error("严重错误：找不到 articlesGrid 元素！");
    // 尝试在 body 末尾添加错误提示
    const errorDiv = document.createElement('div');
    errorDiv.style.cssText = 'position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); background: #ff4444; color: white; padding: 20px; border-radius: 8px; z-index: 10000;';
    errorDiv.textContent = '错误：找不到 articlesGrid 元素！请检查 HTML。';
    document.body.appendChild(errorDiv);
  }
  
  // 延迟一点再加载，确保 DOM 完全准备好
  setTimeout(() => {
    fetchNews();
  }, 100);
});
