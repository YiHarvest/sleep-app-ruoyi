<template>
  <section class="bookshelf-container">
    <div class="bookshelf-header">
      <h3>睡眠卫生</h3>
      <p class="subtitle">睡眠卫生指南</p>
    </div>
    
    <div class="bookshelf-wrapper">
      <!-- 顶层书架 -->
      <div class="bookshelf-level">
        <div class="shelf-board"></div>
        <div class="books-container">
          <div 
            v-for="(book, index) in booksTop" 
            :key="'top-'+index" 
            class="book"
            :class="{ 'active': selectedBook === book.id }"
            @mouseover="hoverBook(book.id)"
            @mouseleave="leaveBook()"
            @click="selectBook(book.id)"
            :style="{ backgroundColor: book.color, left: (index * 105) + 'px' }"
          >
            <div class="book-spine">
              <div class="book-texture"></div>
              <div class="book-title">{{ book.title }}</div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 中层书架 -->
      <div class="bookshelf-level">
        <div class="shelf-board"></div>
        <div class="books-container">
          <div 
            v-for="(book, index) in booksMiddle" 
            :key="'middle-'+index" 
            class="book"
            :class="{ 'active': selectedBook === book.id }"
            @mouseover="hoverBook(book.id)"
            @mouseleave="leaveBook()"
            @click="selectBook(book.id)"
            :style="{ backgroundColor: book.color, left: (index * 105) + 'px' }"
          >
            <div class="book-spine">
              <div class="book-texture"></div>
              <div class="book-title">{{ book.title }}</div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 底层书架 -->
      <div class="bookshelf-level">
        <div class="shelf-board"></div>
        <div class="books-container">
          <div 
            v-for="(book, index) in booksBottom" 
            :key="'bottom-'+index" 
            class="book"
            :class="{ 'active': selectedBook === book.id }"
            @mouseover="hoverBook(book.id)"
            @mouseleave="leaveBook()"
            @click="selectBook(book.id)"
            :style="{ backgroundColor: book.color, left: (index * 105) + 'px' }"
          >
            <div class="book-spine">
              <div class="book-texture"></div>
              <div class="book-title">{{ book.title }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <div class="book-content" v-if="selectedBook !== null">
      <div class="book-content-header">
        <h2>{{ getSelectedBook.title }}</h2>
        <el-button type="text" icon="el-icon-close" @click="closeBook"></el-button>
      </div>
      <div class="book-open">
        <!-- 左侧翻页按钮 -->
        <div class="page-turn-btn page-turn-btn-left" @click="prevPage" :class="{ 'disabled': currentPage <= 1 }">
          <svg viewBox="0 0 24 24" class="page-turn-icon">
            <path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"></path>
          </svg>
        </div>
        
        <!-- 左侧书页 -->
        <div class="book-left-page">
          <div class="book-content-body" v-if="currentPage === 1" v-html="getPageContent(1)"></div>
          <div class="book-content-body" v-else-if="currentPage > 1" v-html="getPageContent(currentPage)"></div>
          <div class="page-number">{{ currentPage }}</div>
        </div>
        
        <!-- 右侧书页 -->
        <div class="book-right-page">
          <div class="book-content-body" v-html="getPageContent(currentPage + 1)"></div>
          <div class="page-number">{{ currentPage + 1 }}</div>
        </div>
        
        <!-- 右侧翻页按钮 -->
        <div class="page-turn-btn page-turn-btn-right" @click="nextPage">
          <svg viewBox="0 0 24 24" class="page-turn-icon">
            <path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"></path>
          </svg>
        </div>
      </div>
    </div>
  </section>
</template>

<script>
export default {
  name: 'SleepHygieneBookshelf',
  data() {
    return {
      hoveredBook: null,
      selectedBook: null,
      currentPage: 1,
      allBooks: [
        {
          id: 1,
          title: '睡眠环境优化',
          color: '#5D8AA8',
          content: `
            <h3>创造理想的睡眠环境</h3>
            <ul>
              <li><strong>温度控制：</strong>保持卧室温度在18-22°C之间，过热或过冷都会影响睡眠质量。</li>
              <li><strong>光线管理：</strong>使用遮光窗帘减少外部光线干扰，睡前避免强光照射。</li>
              <li><strong>噪音控制：</strong>减少环境噪音，必要时可使用白噪音或耳塞。</li>
              <li><strong>舒适床具：</strong>选择合适的床垫和枕头，定期更换床上用品。</li>
              <li><strong>空气质量：</strong>保持卧室通风，空气清新。</li>
            </ul>
          `
        },
        {
          id: 2,
          title: '规律作息时间',
          color: '#7B3F00',
          content: `
            <h3>建立健康的睡眠时间表</h3>
            <ul>
              <li><strong>固定时间：</strong>每天相同时间上床和起床，包括周末。</li>
              <li><strong>避免赖床：</strong>醒来后尽快起床，不要在床上躺太久。</li>
              <li><strong>限制午睡：</strong>如果需要午睡，控制在30分钟以内，避免下午3点后午睡。</li>
              <li><strong>调整生物钟：</strong>利用自然光帮助调整生物钟，早晨接触阳光。</li>
              <li><strong>睡前放松：</strong>建立睡前放松仪式，如阅读、冥想或温水浴。</li>
            </ul>
          `
        },
        {
          id: 3,
          title: '饮食与睡眠',
          color: '#E52B50',
          content: `
            <h3>饮食习惯对睡眠的影响</h3>
            <ul>
              <li><strong>限制咖啡因：</strong>下午和晚上避免摄入咖啡、茶、巧克力等含咖啡因食物。</li>
              <li><strong>避免酒精：</strong>虽然酒精可能帮助入睡，但会降低睡眠质量。</li>
              <li><strong>控制晚餐：</strong>睡前2-3小时完成晚餐，避免过饱或饥饿入睡。</li>
              <li><strong>选择助眠食物：</strong>富含色氨酸的食物如牛奶、香蕉、坚果可能有助于睡眠。</li>
              <li><strong>控制液体摄入：</strong>睡前限制饮水量，减少夜间起床如厕的次数。</li>
            </ul>
          `
        },
        {
          id: 4,
          title: '运动与睡眠',
          color: '#4B5320',
          content: `
            <h3>运动对睡眠质量的积极影响</h3>
            <ul>
              <li><strong>规律运动：</strong>每周至少进行150分钟中等强度有氧运动。</li>
              <li><strong>运动时间：</strong>最好在下午或傍晚早些时候运动，避免睡前3小时内进行剧烈运动。</li>
              <li><strong>户外活动：</strong>增加户外活动时间，接触自然光有助于调节生物钟。</li>
              <li><strong>伸展放松：</strong>睡前可进行轻柔的伸展或瑜伽动作帮助放松身体。</li>
              <li><strong>避免久坐：</strong>减少久坐时间，增加日常活动量。</li>
            </ul>
          `
        },
        {
          id: 5,
          title: '电子设备管理',
          color: '#9966CC',
          content: `
            <h3>减少电子设备对睡眠的干扰</h3>
            <ul>
              <li><strong>蓝光过滤：</strong>睡前使用电子设备时开启蓝光过滤功能或佩戴防蓝光眼镜。</li>
              <li><strong>设备距离：</strong>保持电子设备远离床铺，避免辐射和干扰。</li>
              <li><strong>睡前断网：</strong>睡前1小时关闭手机、电脑等电子设备。</li>
              <li><strong>静音模式：</strong>夜间将设备设为静音或勿扰模式。</li>
              <li><strong>替代活动：</strong>用阅读纸质书籍、听轻音乐等活动替代使用电子设备。</li>
            </ul>
          `
        },
        {
          id: 6,
          title: '压力管理',
          color: '#008B8B',
          content: `
            <h3>减轻压力改善睡眠</h3>
            <ul>
              <li><strong>放松技巧：</strong>学习并实践深呼吸、渐进性肌肉放松等技巧。</li>
              <li><strong>思维记录：</strong>睡前记录担忧事项，制定简单计划，避免思绪干扰睡眠。</li>
              <li><strong>冥想练习：</strong>尝试引导冥想或正念练习帮助平静心绪。</li>
              <li><strong>时间管理：</strong>合理安排日程，避免工作压力影响睡眠。</li>
              <li><strong>寻求支持：</strong>必要时寻求专业心理咨询帮助管理压力和焦虑。</li>
            </ul>
          `
        },
        {
          id: 7,
          title: '睡眠障碍认识',
          color: '#800020',
          content: `
            <h3>了解常见睡眠障碍</h3>
            <ul>
              <li><strong>失眠症：</strong>难以入睡、保持睡眠或早醒，影响日间功能。</li>
              <li><strong>睡眠呼吸暂停：</strong>睡眠中呼吸反复中断，导致睡眠质量下降。</li>
              <li><strong>不宁腿综合征：</strong>休息时腿部不适感，通过活动缓解。</li>
              <li><strong>昼夜节律紊乱：</strong>生物钟与环境不同步，如时差反应。</li>
              <li><strong>就医建议：</strong>持续睡眠问题应咨询医生，接受专业评估。</li>
            </ul>
          `
        },
        {
          id: 8,
          title: '睡眠日志记录',
          color: '#E30B5C',
          content: `
            <h3>记录睡眠模式</h3>
            <ul>
              <li><strong>记录内容：</strong>记录就寝时间、入睡时间、醒来次数、起床时间等。</li>
              <li><strong>日间活动：</strong>记录咖啡因摄入、运动、压力事件等可能影响睡眠的因素。</li>
              <li><strong>主观感受：</strong>评估睡眠质量和日间精力水平。</li>
              <li><strong>发现模式：</strong>通过长期记录识别影响睡眠的因素和模式。</li>
              <li><strong>调整策略：</strong>根据记录结果调整睡眠习惯和环境。</li>
            </ul>
          `
        },
        {
          id: 9,
          title: '老年人睡眠',
          color: '#702963',
          content: `
            <h3>老年人睡眠特点与建议</h3>
            <ul>
              <li><strong>睡眠变化：</strong>了解随年龄增长睡眠结构自然变化，如睡眠变浅、夜醒增多。</li>
              <li><strong>药物影响：</strong>评估药物对睡眠的影响，必要时咨询医生调整。</li>
              <li><strong>慢性疾病：</strong>管理可能影响睡眠的慢性疾病，如关节炎、前列腺问题等。</li>
              <li><strong>白天活动：</strong>保持适当社交和身体活动，避免过长午睡。</li>
              <li><strong>睡眠环境：</strong>特别注意卧室温度、噪音控制和床垫舒适度。</li>
            </ul>
          `
        }
      ]
    };
  },
  computed: {
    booksTop() {
      return this.allBooks.slice(0, 3);
    },
    booksMiddle() {
      return this.allBooks.slice(3, 6);
    },
    booksBottom() {
      return this.allBooks.slice(6, 9);
    },
    getSelectedBook() {
      if (this.selectedBook === null) return {};
      return this.allBooks.find(book => book.id === this.selectedBook) || {};
    }
  },
  methods: {
    hoverBook(id) {
      this.hoveredBook = id;
    },
    leaveBook() {
      this.hoveredBook = null;
    },
    selectBook(id) {
      this.selectedBook = id;
      this.currentPage = 1;
    },
    closeBook() {
      this.selectedBook = null;
      this.currentPage = 1;
    },
    prevPage() {
      if (this.currentPage > 1) {
        this.currentPage -= 2;
      }
    },
    nextPage() {
      this.currentPage += 2;
    },
    getPageContent(pageNum) {
      const book = this.getSelectedBook;
      if (!book.content) return '';
      
      // 提取标题和内容
      const titleMatch = book.content.match(/<h3>.*?<\/h3>/);
      const title = titleMatch ? titleMatch[0] : '';
      
      // 将内容分成多个段落
      const listItems = book.content.match(/<li>.*?<\/li>/g) || [];
      const contentLength = listItems.length;
      
      // 每页显示的段落数量
      const sectionsPerPage = 3;
      
      // 计算当前页应该显示的段落
      const startIndex = (pageNum - 1) * sectionsPerPage;
      const endIndex = Math.min(startIndex + sectionsPerPage, contentLength);
      
      // 如果超出内容范围，返回空字符串
      if (startIndex >= contentLength) return '';
      
      // 第一页显示标题和内容
      if (pageNum === 1) {
        return title + '<ul>' + listItems.slice(0, sectionsPerPage).join('') + '</ul>';
      }
      
      // 返回当前页的内容
      return '<ul>' + listItems.slice(startIndex, endIndex).join('') + '</ul>';
    }
  }
};
</script>

<style lang="scss" scoped>
.bookshelf-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background-color: #010f28;
  border: 1px solid #133365;
  border-radius: 4px;
  color: #fff;
  overflow-y: auto;
  
  .bookshelf-header {
    padding: 20px;
    text-align: center;
    
    h3 {
      margin: 0 0 10px;
      font-size: 1.8em;
      background-image: -webkit-linear-gradient(
        bottom,
        #f9fafe,
        #becbf4,
        #96acec
      );
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    
    .subtitle {
      color: #8E929E;
      font-size: 1.1em;
      margin: 0;
    }
  }
  
  .bookshelf-wrapper {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 85%;
    padding: 30px 20px 40px; /* 调整上下方空间，增加底部padding */
    background-image: linear-gradient(to bottom, #1a2a4a, #0a1525);
    position: relative;
    width: 100%; /* 确保宽度100%以对齐底层 */
    
    &:before {
      content: '';
      position: absolute;
      left: 0;
      right: 0;
      bottom: 0;
      height: 20px;
      background-color: #0a1525;
      box-shadow: 0 -5px 15px rgba(0,0,0,0.5);
      z-index: 0;
    }
    
    &:after {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 100%;
      background-image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100"><rect width="100" height="100" fill="none"/><path d="M0 20 L100 20" stroke="%232a3a5a" stroke-width="0.5" opacity="0.3"/><path d="M0 40 L100 40" stroke="%232a3a5a" stroke-width="0.5" opacity="0.3"/><path d="M0 60 L100 60" stroke="%232a3a5a" stroke-width="0.5" opacity="0.3"/><path d="M0 80 L100 80" stroke="%232a3a5a" stroke-width="0.5" opacity="0.3"/></svg>');
      opacity: 0.5;
      pointer-events: none;
      z-index: 0;
    }
  }
  
  .bookshelf-level {
    position: relative;
    height: 30%;
    display: flex;
    flex-direction: column-reverse; /* 改为column-reverse，让书本在上，书架在下 */
    margin-bottom: 40px;
    margin-top: 4px;
    
    .books-container {
      display: flex;
      justify-content: flex-start; /* 改为靠左排列 */
      align-items: flex-end;
      height: calc(100% - 20px);
      position: relative;
      z-index: 2;
      perspective: 800px;
      transform-style: preserve-3d;
      padding-bottom: 5px; /* 减小底部间距 */
      margin-bottom: 0; /* 确保与书架紧密贴合 */
      padding-left: 40px; /* 添加左侧内边距 */
    }
    
    .shelf-board {
      height: 20px;
      background-color: #3a4a6a;
      box-shadow: 0 -2px 5px rgba(0,0,0,0.3), 0 5px 10px rgba(0,0,0,0.4);
      border-radius: 3px;
      position: relative;
      z-index: 1;
      margin-top: 0; /* 确保与书本紧密贴合 */
      background-image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="100" height="20" viewBox="0 0 100 20"><rect width="100" height="20" fill="%233a4a6a"/><path d="M0 0L100 0L100 2L0 2Z" fill="%234a5a7a" opacity="0.7"/><path d="M0 10L100 10L100 11L0 11Z" fill="%232a3a5a" opacity="0.5"/><path d="M10 2 L10 18" stroke="%232a3a5a" stroke-width="0.5" opacity="0.5"/><path d="M30 2 L30 18" stroke="%232a3a5a" stroke-width="0.5" opacity="0.5"/><path d="M50 2 L50 18" stroke="%232a3a5a" stroke-width="0.5" opacity="0.5"/><path d="M70 2 L70 18" stroke="%232a3a5a" stroke-width="0.5" opacity="0.5"/><path d="M90 2 L90 18" stroke="%232a3a5a" stroke-width="0.5" opacity="0.5"/></svg>');
      &:after {
        content: '';
        position: absolute;
        left: 0;
        right: 0;
        bottom: -8px;
        height: 8px;
        background-color: #2a3a5a;
        transform: perspective(100px) rotateX(60deg);
        transform-origin: top;
        opacity: 0.6;
      }
    }
  }
  
  .book {
    height: 144px; /* 增加书本高度20% */
    width: 96px; /* 增加书本宽度20% */
    margin: 0 5px; /* 减小间距 */
    border-radius: 5px;
    position: relative;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    transform-origin: bottom center;
    transform: translateZ(30px) translateY(0); /* 调整Y轴位置，使书本自然放在书架上 */
    box-shadow: 0 3px 7px rgba(0,0,0,0.6), 0 2px 5px rgba(0,0,0,0.3);
    cursor: pointer;
    background-image: linear-gradient(to bottom, rgba(255,255,255,0.1), rgba(0,0,0,0.1));
    
    &:before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 5px;
      background-color: rgba(255,255,255,0.3);
      border-radius: 5px 5px 0 0;
    }
    
    &:after {
      content: '';
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      height: 3px;
      background-color: rgba(0,0,0,0.4);
      border-radius: 0 0 5px 5px;
    }
    
    &:hover, &.active {
      transform: translateY(-2px) translateZ(20px); /* 修改悬停效果，让书本向上翻开 */
      box-shadow: 0 15px 15px rgba(0,0,0,0.7);
      z-index: 10;
      transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275), box-shadow 0.4s ease;
    }
    
    .book-spine {
      height: 100%;
      width: 100%;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      position: relative;
      overflow: hidden;
      padding: 5px;
      
      .book-texture {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: 
          linear-gradient(to bottom, 
            rgba(255,255,255,0.2) 0%, 
            rgba(255,255,255,0.05) 20%, 
            rgba(255,255,255,0) 40%, 
            rgba(255,255,255,0.05) 60%, 
            rgba(255,255,255,0.1) 80%),
          linear-gradient(to right,
            rgba(0,0,0,0.1) 0%,
            rgba(0,0,0,0) 20%,
            rgba(0,0,0,0) 80%,
            rgba(0,0,0,0.1) 100%);
        opacity: 0.7;
        border-radius: 3px;
        box-shadow: inset 0 0 10px rgba(0,0,0,0.3);
      }
      
      &:after {
        content: '';
        position: absolute;
        top: 5px;
        left: 5px;
        right: 5px;
        bottom: 5px;
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 3px;
        pointer-events: none;
      }
      
      .book-title {
        writing-mode: horizontal-tb;
        text-align: center;
        font-weight: bold;
        color: white;
        text-shadow: 0 0 2px rgba(0,0,0,0.8);
        font-size: 12px;
        padding: 5px;
        letter-spacing: 1px;
        z-index: 2;
        position: relative;
        max-height: 80%;
        overflow: hidden;
        display: -webkit-box;
        -webkit-line-clamp: 3;
        -webkit-box-orient: vertical;
      }
    }
  }
  
  .book-content {
    position: absolute;
    top: 200px;
    left: auto;
    right: 180px;
    bottom: 90px;
    width: 50%;
    background-color: transparent;
    color: #333;
    z-index: 100;
    perspective: 1200px;
    display: flex;
    flex-direction: column;
    
    .book-content-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 10px 20px;
      background-color: #343C56;
      color: white;
      border-radius: 5px 5px 0 0;
      box-shadow: 0 -5px 10px rgba(0,0,0,0.3);
      position: relative;
      z-index: 101;
      
      h2 {
        margin: 0;
        color: white;
        font-family: 'Times New Roman', serif;
      }
    }
    
    .book-open {
      display: flex;
      flex: 1;
      position: relative;
      transform-style: preserve-3d;
      perspective: 2000px;
      
      .page-turn-btn {
        position: absolute;
        top: 50%;
        transform: translateY(-50%);
        width: 40px;
        height: 40px;
        background-color: rgba(255, 255, 255, 0.8);
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        cursor: pointer;
        z-index: 102;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
        
        &:hover {
          background-color: rgba(255, 255, 255, 1);
          box-shadow: 0 4px 8px rgba(0,0,0,0.3);
        }
        
        &.disabled {
          opacity: 0.5;
          cursor: not-allowed;
          
          &:hover {
            background-color: rgba(255, 255, 255, 0.8);
            box-shadow: 0 2px 5px rgba(0,0,0,0.2);
          }
        }
      }
      
      .page-turn-btn-left {
        left: -20px;
      }
      
      .page-turn-btn-right {
        right: -20px;
      }
      
      .page-turn-icon {
        width: 24px;
        height: 24px;
        fill: #333;
      }
      
      .book-left-page, .book-right-page {
        flex: 1;
        background-color: #fff;
        box-shadow: 0 0 20px rgba(0,0,0,0.7);
        position: relative;
        height: 100%;
        transform-style: preserve-3d;
        transition: transform 0.5s ease;
        padding: 20px;
        overflow-y: auto;
      }
      
      .book-left-page {
        border-radius: 5px 0 0 5px;
        background-color: #f8f5e6;
        box-shadow: inset -7px 0 30px -7px rgba(0,0,0,0.4);
        font-family: 'Times New Roman', serif;
        color: #333;
        transform-origin: right center;
        
        &:after {
          content: '';
          position: absolute;
          top: 0;
          right: 0;
          width: 3px;
          height: 100%;
          background: linear-gradient(to right, rgba(0,0,0,0.1), rgba(0,0,0,0.2));
          box-shadow: 2px 0 3px rgba(0,0,0,0.1);
        }
      }
      
      .book-right-page {
        border-radius: 0 5px 5px 0;
        background-color: #f8f5e6;
        box-shadow: inset 7px 0 30px -7px rgba(0,0,0,0.4);
        font-family: 'Times New Roman', serif;
        transform-origin: left center;
      }
      
      .page-number {
        position: absolute;
        bottom: 10px;
        font-family: 'Times New Roman', serif;
        font-style: italic;
        color: #aaa;
      }
      
      .book-left-page .page-number {
        right: 20px;
      }
      
      .book-right-page .page-number {
        right: 20px;
      }
      
      .book-content-body {
        margin-bottom: 30px;
      }
      
      .book-content-body {
        line-height: 1.6;
        
        /* 书页效果 */
        &:before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          width: 40px;
          height: 100%;
          background: linear-gradient(to right, 
            rgba(0,0,0,0.1) 0%,
            rgba(0,0,0,0.05) 5%,
            rgba(0,0,0,0.02) 10%,
            transparent 20%);
          border-right: 1px solid rgba(0,0,0,0.1);
          box-shadow: inset 4px 0 5px rgba(0,0,0,0.1);
          border-radius: 0 0 0 5px;
          z-index: 2;
        }
        
        /* 纸张纹理 */
        &:after {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          right: 0;
          bottom: 0;
          background-image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100"><rect width="100" height="100" fill="none"/><path d="M0 0 L100 0 L100 100 L0 100 Z" stroke="%23f0f0f0" stroke-width="0.5" fill="none" opacity="0.3"/></svg>');
          opacity: 0.4;
          pointer-events: none;
          z-index: 1;
        }
        
        /* 翻页动画效果 */
        &.turning {
          animation: page-turn 1s ease-in-out forwards;
        }
      
      h3 {
        color: #343C56;
        margin-top: 0;
        font-family: 'Times New Roman', serif;
        position: relative;
        z-index: 3;
        border-bottom: 1px solid #eee;
        padding-bottom: 10px;
      }
      
      ul {
        padding-left: 20px;
        position: relative;
        z-index: 3;
      }
      
      li {
        margin-bottom: 10px;
        position: relative;
        z-index: 3;
      }
    }
    
    /* 翻页动画 */
    @keyframes page-turn {
      0% { transform: rotateY(0deg); }
      100% { transform: rotateY(-180deg); }
    }
    
    /* 书本翻页时的阴影效果 */
    .book-right-page:hover {
      box-shadow: inset 50px 0 50px -30px rgba(0,0,0,0.2);
    }
    
    .book-left-page:hover {
      box-shadow: inset -50px 0 50px -30px rgba(0,0,0,0.2);
    }
    }
  }
}
</style>