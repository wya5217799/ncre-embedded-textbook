import json, sys, os
sys.stdout.reconfigure(encoding='utf-8')

with open('C:/Users/27443/Downloads/三级嵌入式题库_38套2318题.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

topics = {
    '01-overview': ['嵌入式系统是', '嵌入式系统的', '不属于嵌入式', '属于嵌入式', '微控制器', 'MCU', '微处理器', 'MPU', 'CISC', 'RISC', '哈佛结构', '冯诺依曼', '冯·诺依曼', '体系结构', '存储结构', '数码相机', '嵌入式CPU', '嵌入式处理器的特点'],
    '02-soc': ['SoC', 'IP核', '软核', '固核', '硬核', 'ASIC', 'FPGA', '片上系统', '集成电路', '半导体', 'EDA', 'VHDL', 'Verilog', '可编程逻辑', '微电子'],
    '03-digital-media': ['音频', '视频', '图像', 'JPEG', 'BMP', 'GIF', 'PNG', 'MPEG', 'MP3', 'WAV', 'PCM', '采样', '量化', '编码', '分辨率', '像素', '位图', '灰度', '颜色', '压缩', '有损', '无损', '帧率', '码率', '存储量', '数字媒体', '多媒体', '汉字', 'ASCII', 'Unicode', 'GBK', 'GB2312', '字符编码', '文本文件'],
    '04-network': ['TCP', 'UDP', 'IP地址', 'HTTP', 'FTP', 'DNS', 'IEEE', 'WiFi', 'Wi-Fi', '802.11', '蓝牙', 'Bluetooth', 'ZigBee', 'USB', 'CAN', '以太网', 'Ethernet', '无线', 'WLAN', '局域网', '广域网', '网络协议', 'OSI', '传感器网络', '物联网', 'IoT', '网桥', '路由', '交换机', '网关', 'MAC地址', '子网', 'DHCP', 'ARP'],
    '01-processor-types': ['处理器分类', '处理器类型', 'DSP', '数字信号处理', '嵌入式微处理器', '片上系统处理器'],
    '02-arm-architecture': ['ARM体系', 'ARM架构', 'ARM7', 'ARM9', 'ARM11', 'Cortex', 'ARM处理器', '流水线', 'pipeline', '三级流水', '五级流水', 'CPSR', 'SPSR', '状态寄存器', '工作模式', 'USR', 'FIQ', 'IRQ', 'SVC', 'ABT', 'UND', 'SYS', '用户模式', '系统模式', '特权模式', '异常模式', '程序状态字', 'N位', 'Z位', 'C位', 'V位', 'T位', 'I位', 'F位', '大端', '小端', 'Endian', '字节序', 'ARM状态', 'Thumb状态', 'R13', 'R14', 'R15', 'SP', 'LR', 'PC', '寄存器'],
    '03-arm-instructions': ['指令', 'LDR', 'STR', 'MOV', 'ADD', 'SUB', 'MUL', 'CMP', 'AND', 'ORR', 'EOR', 'BIC', 'LSL', 'LSR', 'ASR', 'ROR', 'LDM', 'STM', 'SWP', 'MRS', 'MSR', 'BL', 'BX', 'SWI', '条件执行', '寻址方式', '立即数', '寄存器寻址', '变址寻址', '多寄存器', '堆栈寻址', '块拷贝', 'Thumb指令'],
    '04-mixed-programming': ['汇编', 'C语言', '混合编程', 'ATPCS', '过程调用', 'R0-R3', '参数传递', '返回值', 'volatile', 'inline', '内联汇编', '__asm', '启动代码', 'startup', '链接器', '编译器'],
    '01-hardware-amba': ['AMBA', 'AHB', 'APB', 'ASB', '总线', '仲裁', 'DMA', '直接存储器', '中断控制器', '桥接器'],
    '02-memory': ['SDRAM', 'SRAM', 'Flash', 'NAND', 'NOR', 'ROM', 'RAM', 'DRAM', 'EEPROM', '存储器', 'MMU', 'Cache', '虚拟地址', '物理地址', '页表', 'TLB', '高速缓存', '存储层次'],
    '03-io-interface': ['GPIO', 'UART', 'SPI', 'I2C', 'IIC', 'ADC', 'DAC', 'PWM', 'RS232', '串口', '并口', '中断', 'LCD', '液晶', '触摸屏', '键盘扫描', 'LED', '蜂鸣器', '看门狗', 'Watchdog', '定时器', 'Timer', '计数器', 'RTC', '实时时钟'],
    '04-s3c2410': ['S3C2410', 'S3C2440', 'Samsung', '三星', 'GPACON', 'GPBCON', 'GPCCON', 'GPDCON', 'GPECON', 'GPFCON', 'GPGCON', 'GPHCON', 'rGP', 'BANKCON', 'BWSCON', 'nGCS', 'INTMSK', 'SRCPND', 'INTPND', 'SUBSRCPND', 'INTSUBMSK', 'TCFG', 'TCON', 'TCNTB', 'TCMPB', 'ULCON', 'UCON', 'UBRDIV'],
    '01-rtos': ['操作系统', 'RTOS', '实时操作系统', '进程', '线程', '任务调度', '调度算法', '优先级', '抢占', '时间片', '信号量', '互斥', '死锁', '临界区', '任务通信', '消息队列', '邮箱', '事件标志', '内存管理', '中断延迟', '硬实时', '软实时'],
    '02-bsp-bootloader': ['BSP', 'Bootloader', 'U-Boot', 'Vivi', 'RedBoot', '引导程序', '启动加载', 'Boot', '板级支持', '固件', '烧写', '下载'],
    '03-embedded-linux': ['Linux', '内核', 'kernel', '文件系统', '设备驱动', '驱动程序', 'Busybox', 'cramfs', 'yaffs', 'jffs', 'ext', 'NFS', 'rootfs', '根文件系统', '交叉编译', 'arm-linux-gcc', 'Makefile', '模块', 'insmod', 'rmmod', 'make menuconfig', '裁剪'],
    '04-ucos': ['uC/OS', 'μC/OS', 'ucOS', 'UCOS', 'OSTaskCreate', 'OSStart', 'OSInit', 'OSSem', 'OSMbox', 'OSQ', 'OSTime', 'OS_ENTER_CRITICAL', 'OS_EXIT_CRITICAL', 'OS_TCB', 'OSTCBHighRdy', 'OSIntNesting', 'OSIntEnter', 'OSIntExit', 'OS_TASK_IDLE', 'OSTaskStkInit', 'OSCtxSw', '就绪表', '就绪组'],
    '01-dev-process': ['开发流程', '开发模型', '瀑布', '螺旋', '敏捷', 'V模型', '需求分析', '系统设计', '详细设计', '编码', '测试', '单元测试', '集成测试', '系统测试', '调试', 'JTAG', 'ICE', '仿真器', '交叉开发', '宿主机', '目标机', 'GDB', 'gdb', '远程调试'],
    '02-application': ['综合应用', '系统设计', '案例', '项目', '可靠性', '功耗', '安全', '认证']
}

subtopic_to_chapter = {
    '01-overview': 'ch1', '02-soc': 'ch1', '03-digital-media': 'ch1', '04-network': 'ch1',
    '01-processor-types': 'ch2', '02-arm-architecture': 'ch2', '03-arm-instructions': 'ch2', '04-mixed-programming': 'ch2',
    '01-hardware-amba': 'ch3', '02-memory': 'ch3', '03-io-interface': 'ch3', '04-s3c2410': 'ch3',
    '01-rtos': 'ch4', '02-bsp-bootloader': 'ch4', '03-embedded-linux': 'ch4', '04-ucos': 'ch4',
    '01-dev-process': 'ch5', '02-application': 'ch5'
}

all_questions = []
for paper_name in data:
    for q in data[paper_name]:
        q['_paper'] = paper_name
        all_questions.append(q)

def classify_subtopic(q):
    text = q['title'] + ' ' + q.get('analysis', '')
    scores = {}
    for topic, keywords in topics.items():
        score = sum(1 for k in keywords if k.lower() in text.lower())
        if score > 0:
            scores[topic] = score
    if not scores:
        return 'unclassified'
    return max(scores, key=scores.get)

classified = {}
for q in all_questions:
    st = classify_subtopic(q)
    if st not in classified:
        classified[st] = []
    classified[st].append(q)

output = {}
for st, qs in classified.items():
    ch = subtopic_to_chapter.get(st, 'misc')
    if ch not in output:
        output[ch] = {}
    if st not in output[ch]:
        output[ch][st] = []
    output[ch][st].extend(qs)

if 'unclassified' in classified:
    if 'misc' not in output:
        output['misc'] = {}
    output['misc']['unclassified'] = classified['unclassified']

with open('C:/Users/27443/Desktop/嵌入式课本/classified_questions.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

ch_names = {'ch1': '第一章', 'ch2': '第二章', 'ch3': '第三章', 'ch4': '第四章', 'ch5': '第五章', 'misc': '未分类'}
for ch in ['ch1','ch2','ch3','ch4','ch5','misc']:
    if ch in output:
        total = sum(len(qs) for qs in output[ch].values())
        print(f'{ch_names[ch]}: {total} questions')
        for st, qs in output[ch].items():
            mc = sum(1 for q in qs if q['type']=='单项选择题')
            fb = sum(1 for q in qs if q['type']=='填空题')
            comp = sum(1 for q in qs if q['type']=='综合题')
            print(f'  {st}: {len(qs)} (MC:{mc} FB:{fb} Comp:{comp})')
