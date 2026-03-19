import request from '@/utils/request'

// 登录方法
export function login(username, password, code, uuid) {
  const data = {
    username,
    password,
    code,
    uuid
  }
  return request({
    url: '/login',
    headers: {
      isToken: false
    },
    method: 'post',
    data: data
  })
}

// 注册方法
export function register(data) {
  return request({
    url: '/register',
    headers: {
      isToken: false
    },
    method: 'post',
    data: data
  })
}

// 获取用户详细信息
export function getInfo() {
  return request({
    url: '/getInfo',
    method: 'get'
  })
}
// 获取人工智能历史记录
export function listChat(data) {
  return request({
    url: `/listChat?chatType=${data.chatType}&chatType2=${data.chatType2}`,
    method: 'get'
  })
}
// 获取人工智能历史记录
export function listChat1(data) {
  return request({
    url: `/listChat?chatType=0`,
    method: 'get'
  })
}

// 获取设备详情
export function getDeviceDtl(data) {
  return request({
    url: `http://124.222.15.162:8080/autotest/getDeviceDtl?deviceId=${data}`,
    method: 'get'
  })
}

// 获取统计图
export function durationStatistics(data) {
  return request({
    url: `http://124.222.15.162:8080/autotest/durationStatistics?uuidList=${data}`,
    method: 'get'
  })
}
// 清空历史记录
export function resetChat(data) {
  return request({
    url: '/resetChat',
    method: 'post',
    data
  })
}
// 退出方法
export function logout() {
  return request({
    url: '/logout',
    method: 'post'
  })
}

// 获取验证码
export function getCodeImg() {
  return request({
    url: '/captchaImage',
    headers: {
      isToken: false
    },
    method: 'get',
    timeout: 20000
  })
}

// 获取萤石云
export function getvideotoken() {
  const data = {
    appKey: "23279140033f4924a12dd114fe4ce31c", appSecret: "4bba4145468cba005fa52425f7b446d7"
  }
  return request({
    url: "https://open.ys7.com/api/lapp/token/get",
    headers: {
      isToken: false
    },
    method: 'post',
    data: data,
  })
}


// 获取环境token
export function gethuanjing() {
  const data = {
    grant_type: "client_credentials", scope: "device_full_access" 
  }
  return request({
    url: "https://oauth.cleargrass.com/oauth2/token",
    method: 'post',
    params: data,
    headers: {
        "content-type": "application/x-www-form-urlencoded",
        Authorization:
          "Basic S0ZKWTlxSFNnOjVhODJiNzJkOTMyODExZWU4MTlmYzIyYTYzZDFjZmNh",
      },
  })
}

//------------------------------ 设备管理

// 获取设备详情
export function getDevices(data) {
  return request({
    url: `/autotest/getDevices`,
    method: 'get'
  })
}


// 批量开启
export function batchSwitch(data) {
  return request({
    url: '/autotest/batchSwitch',
    method: 'post',
    data
  })
}

// 报告
export function listTestReport(data) {
  return request({
    url: '/autotest/listTestReport',
    method: 'post',
    data
  })
}

// 大屏获取设备参数
export function getSevenStatistics(data) {
  return request({
    url: `/environment/getSevenStatistics?deviceId=${data}`,
    method: 'get'
  })
}

// 大屏获取相关配置
export function ScreenList(data) {
  return request({
    url: `/screen/list?parentId=${data}`,
    method: 'get'
  })
}




// 获取环境检测详情
export function getDtitDeviceInfo(data) {
  return request({
    url: `/environment/getDtitDeviceInfo?deviceId=${data}`,
    method: 'get'
  })
}



// 获取紫外设备参数
export function deviceStatusList(data) {
  return request({
    url: `/autotest/deviceStatusList?uuidList=${data}`,
    method: 'get'
  })
}

// 问卷调查
export function wenjuanAsk(data) {
  return request({
    url: `http://117.68.45.42:45999/ask`,
    method: 'post',
    data
  })
}
// 获取大屏下载文件
export function screenFileList(data) {
  return request({
    url: `/screen/fileList?parentId=${data.parentId}&pageNum=${data.pageNo}&pageSize=${data.pageSize}`,
    method: 'get'
  })
}


// 获取设备日志
export function deviceList(data) {
  return request({
    url: `/device/log/list`,
    method: 'post',
    data
  })
}


// 获取单台设备运行时间数据

export function getDeviceRunTimeData(data) {
  return request({
    url: `/autotest/getDeviceRunTimeData?uuidList=${data}`,
    method: 'get'
  })
}


// 获取睡眠带监测数据

export function sleepDeviceSleepDeviceList(data) {
  return request({
    url: `http://124.222.15.162:8888/admin/sleepDevice/sleepDeviceList?pageNum=${data.pageNum}&pageSize=${data.pageSize}`,
    method: 'get'
  })
}


// 获取睡眠带监测数据具体日期参数

export function sleepDeviceGetSleepData(data) {
  return request({
    url: `http://124.222.15.162:8888/admin/sleepDevice/getSleepData?date=${data.date}&deviceId=${data.deviceId}`,
    method: 'get'
  })
}


// 获取房间

export function roomList(data) {
  return request({
    url: `http://43.142.69.175:8889/room/list?pageSize=15&pageNum=1`,
    method: 'get'
  })
}


// 获取病床

export function BedList(id) {
  return request({
    url: `http://43.142.69.175:8889/bed/list?pageSize=15&pageNum=1&roomId=${id}`,
    method: 'get'
  })
}

// 获取用户预警

export function userWarning(data) {
  return request({
    url: `http://43.142.69.175:8889/user-warning/list?pageSize=1000&pageNum=1&bedId=${data.id}&userId=${data.userId}&resolveStatus=0`,
    method: 'get'
  })
}

// 获取床位信息
export function bedBedinfo(data) {
  return request({
    url: `http://43.142.69.175:8889/bed/bedInfo?bedId=${data.id}`,
    method: 'get'
  })
}

//获取环境传感器

export function environmentGet(data) {
  return request({
    url: `http://43.142.69.175:8889/environment/getData?deviceId=${data.id}`,
    method: 'get'
  })
}


// 获取处理
export function UserWarning(data) {
  return request({
    url: `http://43.142.69.175:8889/user-warning/handleWarning`,
    data,
    method: 'post',
  })
}

//获取睡眠带

export function sleepDeviceList(data) {
  return request({
    url: `http://124.222.15.162:8888/sleepdetail/sleepDevice/list`,
    method: 'get'
  })
}
