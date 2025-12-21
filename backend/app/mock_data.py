from datetime import datetime, timezone

MOCK_NEWS = [
    {
        "id": 1,
        "title": "生成式AI的下一波浪潮：从文本到视频",
        "summary": "多模态模型推动内容生产效率提升，同时带来版权与治理新挑战。",
        "category": "AI",
        "image_url": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800&h=500&fit=crop",
        "read_minutes": 6,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 18, 12, 0, tzinfo=timezone.utc),
            "url": "https://www.theverge.com/"   # ✅ 加这行
        
    },
    {
        "id": 2,
        "title": "AI助手正在改变我们的工作方式",
        "summary": "从自动化到决策支持，企业正在重塑流程与岗位边界。",
        "category": "科技",
        "image_url": "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=800&h=500&fit=crop",
        "read_minutes": 7,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 17, 16, 30, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 3,
        "title": "AI如何颠覆购物体验",
        "summary": "对话式购物与个性化推荐结合，正在改变用户的决策路径。",
        "category": "商业",
        "image_url": "https://images.unsplash.com/photo-1607082349566-187342175e2f?w=800&h=500&fit=crop",
        "read_minutes": 5,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 16, 9, 15, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 4,
        "title": "放弃电动汽车对西方汽车制造商来说可能是危险的",
        "summary": "政府正在引导行业回归汽油车",
        "category": "商业",
        "image_url": "https://images.unsplash.com/photo-1593941707882-a5bac6861d75?w=800&h=500&fit=crop",
        "read_minutes": 4,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 15, 10, 0, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 5,
        "title": "沙特阿拉伯希望建设世界上最便宜的数据中心",
        "summary": "拥有充足的土地和电力，这个王国认为找到了优势",
        "category": "科技",
        "image_url": "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=800&h=500&fit=crop",
        "read_minutes": 5,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 14, 14, 20, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 6,
        "title": "到2033年将圣经翻译成所有语言的竞赛",
        "summary": "大型语言模型正在被应用于上帝的话语",
        "category": "文化",
        "image_url": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=800&h=500&fit=crop",
        "read_minutes": 4,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 13, 11, 30, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 7,
        "title": "下一代网络将为机器而建，而非人类",
        "summary": "AI将代表你浏览、购物和行动",
        "category": "科技",
        "image_url": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=500&fit=crop",
        "read_minutes": 6,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 12, 9, 0, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 8,
        "title": "让中国依赖Nvidia芯片的缺陷计划",
        "summary": "正在推翻美国的出口管制政策",
        "category": "商业",
        "image_url": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&h=500&fit=crop",
        "read_minutes": 3,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 11, 15, 45, tzinfo=timezone.utc),    
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 9,
        "title": "远程办公的未来：混合模式的兴起",
        "summary": "企业正在重新定义工作空间和协作方式",
        "category": "商业",
        "image_url": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=800&h=500&fit=crop",
        "read_minutes": 5,
        "source": "Tech News",
        "published_at": datetime(2025, 12, 10, 13, 15, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 10,
        "title": "量子计算的突破：新算法大幅提升计算速度",
        "summary": "研究人员开发出新的量子算法，有望解决传统计算机无法处理的复杂问题",
        "category": "科技",
        "image_url": "https://images.unsplash.com/photo-1635070041078-e363dbe005cb?w=800&h=500&fit=crop",
        "read_minutes": 8,
        "source": "TechCrunch",
        "published_at": datetime(2025, 12, 19, 10, 0, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 11,
        "title": "ChatGPT-5发布：多模态能力全面升级",
        "summary": "OpenAI 最新模型支持更复杂的推理任务，在多个基准测试中表现优异",
        "category": "AI",
        "image_url": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=500&fit=crop",
        "read_minutes": 6,
        "source": "The Verge",
        "published_at": datetime(2025, 12, 19, 8, 30, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
        
    },
    {
        "id": 12,
        "title": "SpaceX 成功发射第100次火箭任务",
        "summary": "马斯克的太空公司达成重要里程碑，可重复使用火箭技术日趋成熟",
        "category": "科技",
        "image_url": "https://images.unsplash.com/photo-1446776653964-20c1d3a81b06?w=800&h=500&fit=crop",
        "read_minutes": 5,
        "source": "Wired",
        "published_at": datetime(2025, 12, 18, 20, 0, tzinfo=timezone.utc), 
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 13,
        "title": "苹果 Vision Pro 2 传闻：更轻更便宜",
        "summary": "据供应链消息，苹果正在开发第二代混合现实头显，价格有望降低",
        "category": "产品",
        "image_url": "https://images.unsplash.com/photo-1517077304055-6e89abbf09b0?w=800&h=500&fit=crop",
        "read_minutes": 4,
        "source": "Engadget",
        "published_at": datetime(2025, 12, 18, 15, 45, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 14,
        "title": "特斯拉全自动驾驶在中国获批测试",
        "summary": "监管部门批准特斯拉在上海进行全自动驾驶系统测试，标志着重要进展",
        "category": "商业",
        "image_url": "https://images.unsplash.com/photo-1560958089-b8a1929cea89?w=800&h=500&fit=crop",
        "read_minutes": 7,
        "source": "CNET",
        "published_at": datetime(2025, 12, 18, 11, 20, tzinfo=timezone.utc),
    },
    {
        "id": 15,
        "title": "Meta 发布开源大语言模型 Llama 3.5",
        "summary": "新模型在多项基准测试中超越 GPT-4，完全开源供研究使用",
        "category": "AI",
        "image_url": "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=800&h=500&fit=crop",
        "read_minutes": 6,
        "source": "Ars Technica",
        "published_at": datetime(2025, 12, 17, 18, 0, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 16,
        "title": "微软 Copilot 整合 Office 全系列产品",
        "summary": "AI 助手现在可以在 Word、Excel、PowerPoint 中提供智能辅助",
        "category": "AI",
        "image_url": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800&h=500&fit=crop",
        "read_minutes": 5,
        "source": "Mashable",
        "published_at": datetime(2025, 12, 17, 14, 30, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 17,
        "title": "Google 推出 Gemini Ultra：最强 AI 模型",
        "summary": "新模型在数学、编程、推理等任务上表现卓越，挑战 OpenAI 的领先地位",
        "category": "AI",
        "image_url": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=500&fit=crop",
        "read_minutes": 7,
        "source": "Gizmodo",
        "published_at": datetime(2025, 12, 16, 16, 0, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 18,
        "title": "6G 网络研发加速：2030年有望商用",
        "summary": "全球主要科技公司加大 6G 技术投入，预计比 5G 快 100 倍",
        "category": "科技",
        "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&h=500&fit=crop",
        "read_minutes": 6,
        "source": "BBC Technology",
        "published_at": datetime(2025, 12, 16, 12, 15, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 19,
        "title": "字节跳动推出 AI 视频生成工具",
        "summary": "新工具可以快速生成高质量视频内容，挑战 Runway 和 Pika",
        "category": "AI",
        "image_url": "https://images.unsplash.com/photo-1533750516457-a7f992034fec?w=800&h=500&fit=crop",
        "read_minutes": 5,
        "source": "The Guardian Technology",
        "published_at": datetime(2025, 12, 15, 19, 30, tzinfo=timezone.utc),    
        "url": "https://www.theverge.com/"   # ✅ 加这行
    },
    {
        "id": 20,
        "title": "亚马逊 AWS 推出 AI 训练芯片 Trainium 2",
        "summary": "新芯片专为机器学习训练优化，性能提升 4 倍，成本降低 50%",
        "category": "科技",
        "image_url": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&h=500&fit=crop",
        "read_minutes": 6,
        "source": "TechCrunch",
        "published_at": datetime(2025, 12, 15, 14, 0, tzinfo=timezone.utc),
        "url": "https://www.theverge.com/"   # ✅ 加这行            
    },
]

