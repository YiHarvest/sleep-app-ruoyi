<template>
  <div>
    <h1>USB 设备监听示例</h1>
    <p v-if="usbDevice">当前连接的 USB 设备: {{ usbDevice.productName }}</p>
    <p v-else>未检测到 USB 设备</p>
  </div>
</template>
 
<script>
export default {
  data() {
    return {
      usbDevice: null
    };
  },
  mounted() {
    this.listenToUsbEvents();
  },
  methods: {
    listenToUsbEvents() {
      alert(navigator.usb)
      // 监听 USB 设备的连接
      navigator.usb.addEventListener('connect', this.onUsbConnect);
 
      // 监听 USB 设备的断开连接
      navigator.usb.addEventListener('disconnect', this.onUsbDisconnect);
 
      // 获取已连接的设备（如果有）
      navigator.usb.getDevices().then(devices => {
        if (devices.length > 0) {
          this.usbDevice = devices[0];
        }
      });
    },
    onUsbConnect(event) {
      console.log('USB 设备已连接:', event.device);
      this.usbDevice = event.device;
    },
    onUsbDisconnect(event) {
      console.log('USB 设备已断开连接:', event.device);
      this.usbDevice = null;
    }
  },
  beforeDestroy() {
    // 清除事件监听器
    navigator.usb.removeEventListener('connect', this.onUsbConnect);
    navigator.usb.removeEventListener('disconnect', this.onUsbDisconnect);
  }
};
</script>
 
<style scoped>
h1 {
  font-size: 24px;
}
p {
  font-size: 18px;
}
</style>