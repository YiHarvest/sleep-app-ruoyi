<template>
  <div class="api-tester-container">
    <el-card class="box-card">
      <div slot="header" class="clearfix">
        <span>API 连接测试工具</span>
      </div>
      <el-form :model="apiForm" label-width="120px">
        <el-form-item label="请求URL">
          <el-input v-model="apiForm.url" placeholder="请输入API地址，例如：https://cbti.e3.luyouxia.net:13985/chat"></el-input>
        </el-form-item>
        <el-form-item label="请求方法">
          <el-select v-model="apiForm.method" placeholder="请选择请求方法">
            <el-option label="GET" value="GET"></el-option>
            <el-option label="POST" value="POST"></el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="请求头" v-if="showAdvanced">
          <div v-for="(header, index) in apiForm.headers" :key="index" class="header-item">
            <el-input v-model="header.key" placeholder="键" style="width: 40%; margin-right: 10px;"></el-input>
            <el-input v-model="header.value" placeholder="值" style="width: 40%;"></el-input>
            <el-button type="danger" icon="el-icon-delete" circle @click="removeHeader(index)" style="margin-left: 10px;"></el-button>
          </div>
          <el-button type="primary" icon="el-icon-plus" @click="addHeader" style="margin-top: 10px;">添加请求头</el-button>
        </el-form-item>
        <el-form-item label="请求体" v-if="apiForm.method === 'POST'">
          <el-input type="textarea" v-model="apiForm.body" :rows="5" placeholder="请输入JSON格式的请求体"></el-input>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="testConnection" :loading="loading">测试连接</el-button>
          <el-button @click="toggleAdvanced">{{ showAdvanced ? '隐藏高级选项' : '显示高级选项' }}</el-button>
        </el-form-item>
      </el-form>

      <div v-if="testResults.performed">
        <el-divider content-position="center">测试结果</el-divider>
        
        <el-alert
          :title="testResults.success ? '连接成功' : '连接失败'"
          :type="testResults.success ? 'success' : 'error'"
          :description="testResults.message"
          show-icon
          :closable="false"
        >
        </el-alert>
        
        <div class="result-details" v-if="testResults.performed">
          <h4>连接详情：</h4>
          <el-descriptions border>
            <el-descriptions-item label="状态码">{{ testResults.statusCode || 'N/A' }}</el-descriptions-item>
            <el-descriptions-item label="响应时间">{{ testResults.responseTime }}ms</el-descriptions-item>
            <el-descriptions-item label="内容类型">{{ testResults.contentType || 'N/A' }}</el-descriptions-item>
          </el-descriptions>
          
          <h4>HTTPS证书信息：</h4>
          <el-descriptions border v-if="testResults.certificateInfo">
            <el-descriptions-item label="证书状态">{{ testResults.certificateInfo.valid ? '有效' : '无效' }}</el-descriptions-item>
            <el-descriptions-item label="证书主题">{{ testResults.certificateInfo.subject || 'N/A' }}</el-descriptions-item>
            <el-descriptions-item label="证书颁发者">{{ testResults.certificateInfo.issuer || 'N/A' }}</el-descriptions-item>
            <el-descriptions-item label="有效期">{{ testResults.certificateInfo.validFrom }} 至 {{ testResults.certificateInfo.validTo }}</el-descriptions-item>
          </el-descriptions>
          <el-alert
            v-else
            title="无法获取证书信息"
            type="warning"
            :closable="false"
          >
          </el-alert>
          
          <h4>响应头：</h4>
          <el-table :data="responseHeadersArray" border style="width: 100%">
            <el-table-column prop="key" label="名称" width="180"></el-table-column>
            <el-table-column prop="value" label="值"></el-table-column>
          </el-table>
          
          <h4>响应体：</h4>
          <pre class="response-body">{{ testResults.responseBody }}</pre>
          
          <h4>诊断建议：</h4>
          <el-alert
            :title="testResults.diagnostics.title"
            :type="testResults.diagnostics.type"
            :description="testResults.diagnostics.description"
            show-icon
            :closable="false"
          >
          </el-alert>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'ApiTester',
  data() {
    return {
      apiForm: {
        url: 'https://cbti.e3.luyouxia.net:13985/chat',
        method: 'POST',
        headers: [
          { key: 'Content-Type', value: 'application/json' },
          { key: 'token', value: '' }
        ],
        body: JSON.stringify({
          message: "测试消息",
          chatType: "1",
          sourceId: ""
        }, null, 2)
      },
      showAdvanced: false,
      loading: false,
      testResults: {
        performed: false,
        success: false,
        message: '',
        statusCode: null,
        responseTime: 0,
        contentType: '',
        responseHeaders: {},
        responseBody: '',
        certificateInfo: null,
        diagnostics: {
          title: '',
          type: 'info',
          description: ''
        }
      },
      responseHeadersArray: []
    };
  },
  mounted() {
    // 尝试获取token
    const token = uni.getStorageSync('mytoken') || '';
    if (token) {
      const headerIndex = this.apiForm.headers.findIndex(h => h.key === 'token');
      if (headerIndex !== -1) {
        this.apiForm.headers[headerIndex].value = token;
      }
    }
  },
  methods: {
    toggleAdvanced() {
      this.showAdvanced = !this.showAdvanced;
    },
    addHeader() {
      this.apiForm.headers.push({ key: '', value: '' });
    },
    removeHeader(index) {
      this.apiForm.headers.splice(index, 1);
    },
    async testConnection() {
      this.loading = true;
      this.testResults = {
        performed: false,
        success: false,
        message: '',
        statusCode: null,
        responseTime: 0,
        contentType: '',
        responseHeaders: {},
        responseBody: '',
        certificateInfo: null,
        diagnostics: {
          title: '',
          type: 'info',
          description: ''
        }
      };
      
      const startTime = Date.now();
      
      try {
        // 构建请求头
        const headers = {};
        this.apiForm.headers.forEach(header => {
          if (header.key && header.value) {
            headers[header.key] = header.value;
          }
        });
        
        // 发送请求
        const response = await axios({
          url: this.apiForm.url,
          method: this.apiForm.method,
          headers: headers,
          data: this.apiForm.method === 'POST' ? JSON.parse(this.apiForm.body) : undefined,
          timeout: 30000,
          validateStatus: () => true // 允许任何状态码
        });
        
        const responseTime = Date.now() - startTime;
        
        // 处理响应头
        this.responseHeadersArray = Object.entries(response.headers).map(([key, value]) => ({
          key,
          value
        }));
        
        // 更新测试结果
        this.testResults = {
          performed: true,
          success: response.status >= 200 && response.status < 300,
          message: `请求${response.status >= 200 && response.status < 300 ? '成功' : '失败'}，状态码: ${response.status}`,
          statusCode: response.status,
          responseTime: responseTime,
          contentType: response.headers['content-type'] || '',
          responseHeaders: response.headers,
          responseBody: typeof response.data === 'object' ? JSON.stringify(response.data, null, 2) : response.data,
          certificateInfo: this.extractCertificateInfo(response),
          diagnostics: this.generateDiagnostics(response, responseTime)
        };
      } catch (error) {
        const responseTime = Date.now() - startTime;
        
        console.error('API测试失败:', error);
        
        this.testResults = {
          performed: true,
          success: false,
          message: `请求失败: ${error.message}`,
          statusCode: error.response?.status || null,
          responseTime: responseTime,
          contentType: error.response?.headers?.['content-type'] || '',
          responseHeaders: error.response?.headers || {},
          responseBody: error.response?.data ? (typeof error.response.data === 'object' ? JSON.stringify(error.response.data, null, 2) : error.response.data) : error.message,
          certificateInfo: null,
          diagnostics: this.generateErrorDiagnostics(error)
        };
        
        // 处理响应头（如果有）
        if (error.response?.headers) {
          this.responseHeadersArray = Object.entries(error.response.headers).map(([key, value]) => ({
            key,
            value
          }));
        } else {
          this.responseHeadersArray = [];
        }
      } finally {
        this.loading = false;
      }
    },
    extractCertificateInfo(response) {
      // 浏览器环境中无法直接获取证书信息
      // 这里返回一个模拟的证书信息
      return {
        valid: response.status !== 0, // 状态码为0通常表示证书问题
        subject: '无法在浏览器中获取',
        issuer: '无法在浏览器中获取',
        validFrom: '无法在浏览器中获取',
        validTo: '无法在浏览器中获取'
      };
    },
    generateDiagnostics(response, responseTime) {
      // 根据响应生成诊断信息
      if (response.status >= 200 && response.status < 300) {
        if (responseTime > 5000) {
          return {
            title: '连接成功但响应较慢',
            type: 'warning',
            description: `响应时间为${responseTime}ms，超过5秒，可能会影响用户体验。建议检查服务器负载或网络连接。`
          };
        }
        
        // 检查响应格式
        try {
          if (typeof response.data === 'object') {
            if (!response.data.data && !response.data.msg) {
              return {
                title: '响应格式可能有问题',
                type: 'warning',
                description: '响应成功但缺少预期的数据字段(data或msg)，可能会导致客户端解析错误。'
              };
            }
          } else if (typeof response.data === 'string' && response.headers['content-type']?.includes('application/json')) {
            return {
              title: '内容类型不匹配',
              type: 'warning',
              description: '服务器声明返回JSON但实际返回了文本，可能导致解析错误。'
            };
          }
        } catch (e) {
          // 忽略解析错误
        }
        
        return {
          title: '连接正常',
          type: 'success',
          description: '服务器响应正常，没有发现明显问题。'
        };
      } else if (response.status >= 400 && response.status < 500) {
        return {
          title: '客户端请求错误',
          type: 'error',
          description: `服务器返回${response.status}错误，表示请求参数可能有误。检查请求体和认证信息。`
        };
      } else if (response.status >= 500) {
        return {
          title: '服务器内部错误',
          type: 'error',
          description: `服务器返回${response.status}错误，表示服务器内部出现问题。请联系服务器管理员。`
        };
      }
      
      return {
        title: '未知状态',
        type: 'info',
        description: `服务器返回了非标准状态码${response.status}，无法确定具体问题。`
      };
    },
    generateErrorDiagnostics(error) {
      if (error.message.includes('Network Error')) {
        return {
          title: '网络连接错误',
          type: 'error',
          description: '无法连接到服务器，可能是由于：1. 服务器未运行 2. 网络连接问题 3. CORS策略限制 4. 防火墙拦截'
        };
      } else if (error.message.includes('timeout')) {
        return {
          title: '请求超时',
          type: 'error',
          description: '服务器响应时间过长，可能是由于：1. 服务器负载过高 2. 网络延迟大 3. 请求处理复杂需要更长时间'
        };
      } else if (error.message.includes('certificate') || error.message.includes('SSL')) {
        return {
          title: 'SSL/TLS证书错误',
          type: 'error',
          description: '服务器的SSL证书有问题，可能是由于：1. 证书已过期 2. 证书不被信任 3. 证书域名不匹配 4. 证书配置错误'
        };
      } else if (error.message.includes('frame size') || error.message.includes('corrupted frame')) {
        return {
          title: '响应格式错误',
          type: 'error',
          description: '服务器返回了无法解析的响应格式，可能是由于：1. HTTPS配置错误 2. 服务器响应头设置不正确 3. 代理服务器干扰了响应'
        };
      }
      
      return {
        title: '未知错误',
        type: 'error',
        description: `发生错误：${error.message}。建议检查网络连接和服务器状态。`
      };
    }
  }
};
</script>

<style scoped>
.api-tester-container {
  padding: 20px;
}

.header-item {
  display: flex;
  align-items: center;
  margin-bottom: 10px;
}

.result-details {
  margin-top: 20px;
}

.response-body {
  background-color: #f5f7fa;
  border: 1px solid #e4e7ed;
  border-radius: 4px;
  padding: 10px;
  overflow-x: auto;
  white-space: pre-wrap;
  word-break: break-word;
  max-height: 300px;
  overflow-y: auto;
}

h4 {
  margin-top: 20px;
  margin-bottom: 10px;
  font-weight: bold;
}
</style>