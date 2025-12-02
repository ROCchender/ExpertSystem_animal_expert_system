from cx_Freeze import setup, Executable

# 设置打包选项
options = {
    'build_exe': {
        'include_files': [],  # 可以添加需要包含的额外文件
        'includes': [],  # 需要包含的模块
        'excludes': [],  # 需要排除的模块
        'optimize': 0,  # 优化级别 (0, 1, 2)
    }
}

# 创建可执行文件对象
executables = [
    Executable(
        script='源代码/animal_expert_system.py',  # 主脚本文件
        base=None,  # Windows GUI应用使用'Win32GUI'，控制台应用使用None
        target_name='animal_expert_system.exe',  # 生成的可执行文件名
        shortcut_name='动物识别专家系统',  # 快捷方式名称
        shortcut_dir='DesktopFolder',  # 快捷方式安装位置
    )
]

# 执行打包
setup(
    name='Animal Expert System',  # 应用名称
    version='1.0',  # 版本号
    description='一个基于产生式系统的动物识别专家系统',  # 描述
    author='Your Name',  # 作者
    options=options,
    executables=executables
)
