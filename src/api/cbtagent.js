import request from '@/utils/request'
import { Message } from 'element-ui'
import axios from 'axios'

// CBT-I认知疗法聊天接口
export function chatWithAgent(data) {
  console.log('发送CBT请求:', data)
  
  // 使用axios直接发送请求，绕过request拦截器
  return axios({
    url: 'http://cbti.e3.luyouxia.net:13985/chat',
    method: 'post',
    data: JSON.stringify(data), // 确保数据被正确序列化为JSON字符串
    timeout: 60000, // 增加超时时间到60秒
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json'
    }
  }).then(response => {
    console.log('CBT请求成功:', response.data)
    return response
  }).catch(error => {
    console.error('CBT请求错误详情:', error)
    // 记录更详细的错误信息
    if (error.response) {
      console.error('错误状态码:', error.response.status)
      console.error('错误数据:', error.response.data)
    } else if (error.request) {
      console.error('未收到响应:', error.request)
      console.error('请求URL:', 'http://cbti.e3.luyouxia.net:13985/chat')
    } else {
      console.error('请求配置错误:', error.message)
    }
    return Promise.reject(error)
  })
}

// 发送开始消息的方法
export function sendStartMessage(userId) {
  return chatWithAgent({
    user_id: userId,
    message: '开始'
  })
}