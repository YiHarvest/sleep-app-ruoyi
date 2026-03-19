<template>
  <section class="cbt-chat-container">
    <div class="chat-header">
      <h3>认知疗法对话</h3>
    </div>

    <div class="chat-messages" ref="chatMessages">
      <div v-for="(message, index) in messages" :key="index" :class="['message', message.isUser ? 'user-message' : 'agent-message']">
        <div class="message-avatar">
          <img :src="message.isUser ? require('@/assets/bedroom/xiaobai.jpg') : require('@/assets/bedroom/xiaojin.jpg')" alt="Avatar">
        </div>
        <div class="message-content">
          <div class="message-header">
            <span class="message-name">{{ message.isUser ? '访客' : 'CBT-I助手' }}</span>
            <span class="message-time">{{ message.time }}</span>
          </div>
          <div class="message-body" v-if="!message.isTable" v-html="message.content"></div>
          <div class="thought-record-table" v-else>
            <el-table
              :data="message.tableData"
              style="width: 100%"
              :header-cell-style="{background:'#343C56', color: 'white'}"
              :cell-style="{background:'rgba(52, 60, 86, 0.7)', color: 'white'}">
              <el-table-column prop="event" label="事件" width="150"></el-table-column>
              <el-table-column prop="thought" label="自动思维" width="150"></el-table-column>
              <el-table-column prop="emotion" label="情绪反应" width="120"></el-table-column>
              <el-table-column prop="distortion" label="思维扭曲类型" width="150"></el-table-column>
              <el-table-column prop="alternative" label="替代性思维" min-width="200"></el-table-column>
            </el-table>
          </div>
        </div>
      </div>
    </div>

    <div class="command-buttons">
      <el-button type="info" size="small" @click="fillCommand('record')">思维记录表</el-button>
      <el-button type="info" size="small" @click="fillCommand('restructure')">认知重构</el-button>
      <el-button type="info" size="small" @click="fillCommand('sleep')">睡眠限制</el-button>
      <el-button type="info" size="small" @click="fillCommand('stimulus')">刺激控制</el-button>
      <el-button type="info" size="small" @click="fillCommand('integrated')">综合干预</el-button>
      <el-button type="info" size="small" @click="fillCommand('progress')">进展报告</el-button>
      <el-button type="info" size="small" @click="fillCommand('exit')">结束会话</el-button>
    </div>

    <div class="chat-input">
      <el-input
        type="textarea"
        :rows="3"
        placeholder="请输入内容或指令..."
        v-model="inputMessage"
        @keyup.enter.native="sendMessage"
      ></el-input>
      <el-button type="primary" @click="sendMessage">发送</el-button>
    </div>
  </section>
</template>

<script>
import { chatWithAgent } from '@/api/cbtagent'
import { marked } from 'marked'
import axios from 'axios'

export default {
  name: 'CbtChat',
  data() {
    return {
      messages: [],
      inputMessage: '',
      userId: null,
      isFirstMessage: true,
      loading: false
    }
  },
  mounted() {
    // 生成随机用户ID或从localStorage获取
    this.userId = localStorage.getItem('cbt_user_id') || this.generateUserId()
    localStorage.setItem('cbt_user_id', this.userId)

    // 获取欢迎消息
    this.getWelcomeMessage()
  },
  methods: {
    generateUserId() {
      return 'user_' + Math.random().toString(36).substr(2, 9)
    },

    // 发送开始消息的方法，供父组件调用
    sendStartMessage() {
      if (this.loading) return
      this.loading = true

      // 定义API地址和备用地址
      const primaryUrl = 'http://cbti.e3.luyouxia.net:13985/chat';
      const backupUrl = 'http://124.222.15.162:13985/chat'; // 备用地址

      // 创建请求配置
      const requestConfig = {
        method: 'post',
        data: {
          user_id: this.userId,
          message: '开始'
        },
        timeout: 60000,
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        }
      };

      // 处理响应的函数
      const handleResponse = (response) => {
        console.log('开始消息响应:', response.data)
        this.addMessage({
          content: this.formatMarkdown(response.data.response || response.data),
          isUser: false,
          time: this.formatTime(),
          isTable: false
        })
        this.loading = false
        this.scrollToBottom()
      };

      // 尝试主服务器
      console.log('尝试连接主服务器发送开始消息...');
      axios({
        url: primaryUrl,
        ...requestConfig
      }).then(response => {
        handleResponse(response);
      }).catch(error => {
        console.error('主服务器连接失败，尝试备用服务器:', error)

        // 主服务器失败，尝试备用服务器
        axios({
          url: backupUrl,
          ...requestConfig
        }).then(response => {
          console.log('备用服务器开始消息响应成功')
          handleResponse(response);
        }).catch(secondError => {
          console.error('备用服务器也连接失败:', secondError)
          let errorMessage = '发送开始消息失败，请稍后再试。'

          // 提供更详细的错误信息
          if (secondError.message && secondError.message.includes('Network Error')) {
            errorMessage = '网络连接错误，请检查您的网络连接或服务器是否可用。'
          } else if (secondError.message && secondError.message.includes('timeout')) {
            errorMessage = '请求超时，服务器响应时间过长，请稍后再试。'
          } else if (secondError.response && secondError.response.status) {
            errorMessage = `服务器错误 (${secondError.response.status})，请联系管理员。`
          }

          this.addMessage({
            content: errorMessage,
            isUser: false,
            time: this.formatTime(),
            isTable: false
          })
          this.loading = false
        })
      })
    },

    getWelcomeMessage() {
      this.loading = true
      // 定义API地址和备用地址
      const primaryUrl = 'http://cbti.e3.luyouxia.net:13985/chat';
      const backupUrl = 'http://124.222.15.162:13985/chat'; // 备用地址

      // 创建请求配置
      const requestConfig = {
        method: 'post',
        data: {
          user_id: this.userId,
          message: '欢迎',
          is_first_message: true
        },
        timeout: 60000,
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        }
      };

      // 尝试主地址
      console.log('尝试连接主服务器...');
      axios({
        url: primaryUrl,
        ...requestConfig
      }).then(response => {
        console.log('欢迎消息响应:', response.data)
        this.addMessage({
          content: response.data.response || response.data,
          isUser: false,
          time: this.formatTime(),
          isTable: false
        })
        this.loading = false
      }).catch(error => {
        console.error('主服务器连接失败，尝试备用服务器:', error)

        // 主服务器失败，尝试备用服务器
        axios({
          url: backupUrl,
          ...requestConfig
        }).then(response => {
          console.log('备用服务器欢迎消息响应:', response.data)
          this.addMessage({
            content: response.data.response || response.data,
            isUser: false,
            time: this.formatTime(),
            isTable: false
          })
          this.loading = false
        }).catch(secondError => {
          console.error('备用服务器也连接失败:', secondError)
          let errorMessage = '获取欢迎消息失败，请稍后再试。'

          // 提供更详细的错误信息
          if (secondError.message && secondError.message.includes('Network Error')) {
            errorMessage = '网络连接错误，请检查您的网络连接或服务器是否可用。'
          } else if (secondError.message && secondError.message.includes('timeout')) {
            errorMessage = '请求超时，服务器响应时间过长，请稍后再试。'
          } else if (secondError.response && secondError.response.status) {
            errorMessage = `服务器错误 (${secondError.response.status})，请联系管理员。`
          }

          this.addMessage({
            content: errorMessage,
            isUser: false,
            time: this.formatTime(),
            isTable: false
          })
          this.loading = false
        })
      })
    },

    sendMessage() {
      if (!this.inputMessage.trim() || this.loading) return

      // 添加用户消息到聊天
      this.addMessage({
        content: this.inputMessage,
        isUser: true,
        time: this.formatTime(),
        isTable: false
      })

      const message = this.inputMessage.trim()
      this.inputMessage = ''
      this.loading = true

      // 定义API地址和备用地址
      const primaryUrl = 'http://cbti.e3.luyouxia.net:13985/chat';
      const backupUrl = 'http://124.222.15.162:13985/chat'; // 备用地址

      // 创建请求配置
      const requestConfig = {
        method: 'post',
        data: {
          user_id: this.userId,
          message: message
        },
        timeout: 60000,
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        }
      };

      // 处理响应的函数
      const handleResponse = (response) => {
        console.log('消息响应:', response.data)
        // 获取响应内容，兼容不同的响应格式
        const responseText = response.data.response || response.data;

        // 检查是否是表格数据(record指令的响应)
        if (message.toLowerCase() === 'record' && responseText && responseText.includes('|')) {
          // 解析Markdown表格为JSON数据
          const tableData = this.parseMarkdownTable(responseText)
          this.addMessage({
            content: '<h3 style="color:#4dabf7;margin-bottom:10px;text-align:center;">思维记录表</h3><p style="color:#8E929E;font-style:italic;margin-bottom:15px;">以下是基于您的对话内容识别出的负性思维模式</p>',
            isUser: false,
            time: this.formatTime(),
            isTable: true,
            tableData: tableData
          })
        } else {
          // 普通文本响应
          this.addMessage({
            content: this.formatMarkdown(responseText),
            isUser: false,
            time: this.formatTime(),
            isTable: false
          })
        }
        this.loading = false
        this.scrollToBottom()
      };

      // 尝试主服务器
      console.log('尝试连接主服务器发送消息...');
      axios({
        url: primaryUrl,
        ...requestConfig
      }).then(response => {
        handleResponse(response);
      }).catch(error => {
        console.error('主服务器连接失败，尝试备用服务器:', error)

        // 主服务器失败，尝试备用服务器
        axios({
          url: backupUrl,
          ...requestConfig
        }).then(response => {
          console.log('备用服务器消息响应成功')
          handleResponse(response);
        }).catch(secondError => {
          console.error('备用服务器也连接失败:', secondError)
          let errorMessage = '发送消息失败，请稍后再试。'

          // 提供更详细的错误信息
          if (secondError.message && secondError.message.includes('Network Error')) {
            errorMessage = '网络连接错误，请检查您的网络连接或服务器是否可用。'
          } else if (secondError.message && secondError.message.includes('timeout')) {
            errorMessage = '请求超时，服务器响应时间过长，请稍后再试。'
          } else if (secondError.response && secondError.response.status) {
            errorMessage = `服务器错误 (${secondError.response.status})，请联系管理员。`
          }

          this.addMessage({
            content: errorMessage,
            isUser: false,
            time: this.formatTime(),
            isTable: false
          })
          this.loading = false
        })
      })
    },

    addMessage(message) {
      this.messages.push(message)
      this.$nextTick(() => {
        this.scrollToBottom()
      })
    },

    scrollToBottom() {
      const container = this.$refs.chatMessages
      if (container) {
        container.scrollTop = container.scrollHeight
      }
    },

    fillCommand(command) {
      this.inputMessage = command
    },

    formatTime() {
      const now = new Date()
      return now.toLocaleTimeString('zh-CN', {
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: false
      })
    },

    formatMarkdown(text) {
      return marked(text)
    },

    parseMarkdownTable(markdownText) {
      // 分割表格行
      const lines = markdownText.split('\n').filter(line => line.trim() !== '')

      // 找到表头行和分隔行
      let headerIndex = -1
      let separatorIndex = -1

      for (let i = 0; i < lines.length; i++) {
        if (lines[i].includes('|')) {
          if (headerIndex === -1) {
            headerIndex = i
          } else if (lines[i].replace(/[^|\-]/g, '') === lines[i] && separatorIndex === -1) {
            separatorIndex = i
          }
        }
      }

      if (headerIndex === -1 || separatorIndex === -1) {
        return []
      }

      // 解析表头
      const headers = lines[headerIndex].split('|')
        .map(h => h.trim())
        .filter(h => h !== '')

      // 解析数据行
      const tableData = []
      for (let i = separatorIndex + 1; i < lines.length; i++) {
        if (lines[i].includes('|')) {
          const rowData = lines[i].split('|')
            .map(cell => cell.trim())
            .filter(cell => cell !== '')

          if (rowData.length >= 5) {
            tableData.push({
              event: rowData[0],
              thought: rowData[1],
              emotion: rowData[2],
              distortion: rowData[3],
              alternative: rowData[4]
            })
          }
        }
      }

      return tableData
    }
  }
}
</script>

<style lang="scss" scoped>
.cbt-chat-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background-color: #010f28;
  border: 1px solid #133365;
  border-radius: 4px;
  color: #fff;

  .chat-header {
    padding: 20px;
    background-color: #343C56;
    border-bottom: 1px solid #133365;
    text-align: center;

    h3 {
      margin: 0 0 10px;
      font-size: 1.8em;
      //background-image: -webkit-linear-gradient(
      //  bottom,
      //  #f9fafe,
      //  #becbf4,
      //  #96acec
      //);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: transparent;
    }
  }

  .chat-messages {
    flex: 1;
    overflow-y: auto;
    padding: 15px;
    display: flex;
    flex-direction: column;
    gap: 15px;

    .message {
      display: flex;
      margin-bottom: 15px;

      &.user-message {
        flex-direction: row-reverse;

        .message-content {
          background-color: rgba(19, 51, 101, 0.7);
          border-radius: 15px 0 15px 15px;
          margin-right: 10px;
        }
      }

      &.agent-message .message-content {
        background-color: rgba(52, 60, 86, 0.7);
        border-radius: 0 15px 15px 15px;
        margin-left: 10px;
      }

      .message-avatar {
        width: 40px;
        height: 40px;
        flex-shrink: 0;

        img {
          width: 100%;
          height: 100%;
          border-radius: 50%;
          object-fit: cover;
        }
      }

      .message-content {
        padding: 10px 15px;
        max-width: 80%;

        .message-header {
          display: flex;
          justify-content: space-between;
          margin-bottom: 5px;
          font-size: 0.9em;

          .message-name {
            font-weight: bold;
          }

          .message-time {
            color: #8E929E;
          }
        }

        .message-body {
          word-break: break-word;
          line-height: 1.5;

          ::v-deep p {
            margin: 0 0 10px 0;
          }

          ::v-deep ul, ::v-deep ol {
            padding-left: 20px;
          }

          ::v-deep a {
            color: #4dabf7;
            text-decoration: none;

            &:hover {
              text-decoration: underline;
            }
          }
        }

        .thought-record-table {
          margin-top: 10px;
          overflow-x: auto;
          max-width: 100%;
          width: 100%;

          ::v-deep .el-table {
            background-color: transparent;
            color: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 0 15px rgba(0, 0, 0, 0.3);
            table-layout: fixed;
            width: 100%;

            &::before {
              display: none;
            }

            th.is-leaf {
              border-bottom: 1px solid #133365;
              font-weight: bold;
              padding: 12px 8px;
              background: linear-gradient(to bottom, #3a4674, #343C56) !important;
            }

            td, th {
              border-bottom: 1px solid #133365;
              padding: 10px 8px;
              word-break: break-word;
              white-space: normal;
              line-height: 1.5;
            }

            tr:nth-child(odd) td {
              background-color: rgba(52, 60, 86, 0.9) !important;
            }

            tr:nth-child(even) td {
              background-color: rgba(52, 60, 86, 0.7) !important;
            }

            tr:hover td {
              background-color: rgba(19, 51, 101, 0.8) !important;
              transition: background-color 0.3s;
            }
          }
        }
      }
    }
  }

  .command-buttons {
    padding: 10px 15px 0;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    border-top: 1px solid #133365;

    .el-button {
      margin: 0;
      background-color: rgba(19, 51, 101, 0.7);
      border-color: #133365;

      &:hover {
        background-color: rgba(52, 60, 86, 0.9);
      }
    }
  }

  .chat-input {
    padding: 15px;
    display: flex;
    gap: 10px;

    .el-textarea {
      flex: 1;

      ::v-deep .el-textarea__inner {
        background-color: rgba(255, 255, 255, 0.1);
        border: 1px solid #133365;
        color: white;
        resize: none;

        &::placeholder {
          color: #8E929E;
        }
      }
    }

    .el-button {
      align-self: flex-end;
    }
  }
}
</style>
