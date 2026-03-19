// API测试工具路由
export default [
  {
    path: '/tools/api-tester',
    component: (resolve) => require(['@/views/tools/api-tester'], resolve),
    name: 'ApiTester',
    meta: { title: 'API测试工具', icon: 'tool' }
  }
];