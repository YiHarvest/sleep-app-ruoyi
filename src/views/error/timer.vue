<template>
  <div>
    <p style="font-size:32px;">{{ time }}</p>
  </div>
</template>
 
<script>
export default {
  data() {
    return {
      timer1:null,
      seconds:0
    };
  },
  computed: {
    time() {
      if( this.is30 && this.seconds >= 1800){
        let time = Math.floor(this.seconds/1800)*1800
        this.seconds = this.seconds - time
      }
      const hours = this.pad(Math.floor(this.seconds / 3600));
      const minutes = this.pad(Math.floor((this.seconds % 3600) / 60));
      const secs = this.pad(this.seconds % 60);
      return `${hours}:${minutes}:${secs}`;
    },
  },
  props: {
    isStop: {
      type: Boolean,
      default: false
    },
    seconds1: {
      type: Number,
      default: ''
    },
    is30:{
      type:Boolean,
      default:false
    }
  },
  watch:{
    isStop(newValue,oldValue){
      if(newValue){
        clearInterval(this.timer1);
      }else{
        this.timer1 = setInterval(() => {
          this.seconds++;
        }, 1000);
      }

    },
    seconds1(newValue,oldValue){
      this.seconds = newValue
    }
  },
  created() {
    this.timer1 = setInterval(() => {
      this.seconds++;
    }, 1000);
  },
  beforeDestroy() {

    if (this.timer1) {
      clearInterval(this.timer1);
    }
  },
  methods: {
    pad(num) {
      return num < 10 ? '0' + num : num;
    },
  },
};
</script>