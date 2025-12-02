import os
import sys
import subprocess
import time


def get_desktop_path():
    """获取桌面路径"""
    return os.path.join(os.path.expanduser("~"), "Desktop")


def run_question_processor():
    """运行题库处理脚本"""
    desktop = get_desktop_path()
    script_path = os.path.join(desktop, "process_excel_questions.py")

    print("=" * 60)
    print("📚 智能题库处理系统")
    print("=" * 60)

    # 检查脚本是否存在
    if not os.path.exists(script_path):
        print(f"❌ 错误: 未找到处理脚本: {script_path}")
        print("请确保 process_excel_questions.py 文件在桌面上")
        return False

    print(f"✅ 找到处理脚本: {script_path}")

    # 检查Excel文件是否存在
    excel_files = ['题库1.xlsx', '题库2.xlsx']
    missing_files = []

    for excel_file in excel_files:
        file_path = os.path.join(desktop, excel_file)
        if not os.path.exists(file_path):
            missing_files.append(excel_file)
        else:
            print(f"✅ 找到Excel文件: {excel_file}")

    if missing_files:
        print(f"⚠️ 警告: 未找到以下Excel文件: {', '.join(missing_files)}")
        print("请将文件放在桌面上或修改脚本中的文件名")
        response = input("是否继续处理现有文件? (y/n): ")
        if response.lower() != 'y':
            return False

    # 运行处理脚本
    print("\n" + "=" * 60)
    print("🚀 开始处理题库文件...")
    print("=" * 60)

    try:
        # 切换到桌面目录
        original_dir = os.getcwd()
        os.chdir(desktop)

        # 运行脚本
        result = subprocess.run([sys.executable, "process_excel_questions.py"],
                                capture_output=True, text=True, encoding='utf-8')

        # 输出结果
        print("📋 处理结果:")
        print("-" * 40)
        print(result.stdout)

        if result.stderr:
            print("❌ 错误信息:")
            print("-" * 40)
            print(result.stderr)

        # 检查生成的文件
        generated_files = ['combined_question_bank.py', 'combined_question_bank.json']
        print("\n📁 生成文件检查:")
        print("-" * 40)

        for file in generated_files:
            file_path = os.path.join(desktop, file)
            if os.path.exists(file_path):
                file_size = os.path.getsize(file_path)
                print(f"✅ {file} - 大小: {file_size} 字节")
            else:
                print(f"❌ {file} - 未生成")

        # 返回原目录
        os.chdir(original_dir)

        return result.returncode == 0

    except Exception as e:
        print(f"❌ 运行脚本时出错: {e}")
        return False


def create_quick_launcher():
    """创建快速启动脚本"""
    desktop = get_desktop_path()
    launcher_content = '''import os
import sys

def main():
    """题库处理快速启动"""
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    script_path = os.path.join(desktop, "process_excel_questions.py")

    if os.path.exists(script_path):
        os.chdir(desktop)
        os.system(f'python "{script_path}"')
        input("\\n按回车键退出...")
    else:
        print("未找到处理脚本，请确保 process_excel_questions.py 在桌面上")

if __name__ == "__main__":
    main()
'''

    launcher_path = os.path.join(desktop, "快速处理题库.bat")
    with open(launcher_path, 'w', encoding='utf-8') as f:
        f.write('@echo off\n')
        f.write('chcp 65001 >nul\n')
        f.write('echo 正在处理题库文件...\n')
        f.write(f'cd /d "{desktop}"\n')
        f.write('python process_excel_questions.py\n')
        f.write('pause\n')

    print(f"✅ 已创建快速启动脚本: {launcher_path}")


def show_usage_instructions():
    """显示使用说明"""
    print("\n" + "=" * 60)
    print("📖 使用说明")
    print("=" * 60)
    print("""
1. 确保以下文件在桌面上:
   - process_excel_questions.py (题库处理脚本)
   - 题库1.xlsx (Excel题库文件)
   - 题库2.xlsx (Excel题库文件)

2. 运行此脚本后，会在桌面生成:
   - combined_question_bank.py (Python格式题库)
   - combined_question_bank.json (JSON格式题库)

3. 在刷题程序中使用:
   - 将生成的 combined_question_bank.py 复制到项目目录
   - 在刷题程序中添加: from combined_question_bank import question_bank
   - 替换原有的题库数据: self.questions = question_bank

4. 快捷方式:
   - 桌面上会生成"快速处理题库.bat"
   - 双击即可快速处理题库，无需打开Python环境
""")


def main():
    """主函数"""
    print("🎯 题库处理系统启动器")
    print("正在初始化...")
    time.sleep(1)

    # 运行处理脚本
    success = run_question_processor()

    if success:
        print("\n🎉 题库处理完成!")

        # 创建快速启动器
        create_quick_launcher()

        # 显示使用说明
        show_usage_instructions()

        # 打开桌面文件夹
        desktop = get_desktop_path()
        print(f"\n📂 打开桌面文件夹查看生成的文件: {desktop}")

        # 询问是否打开文件夹
        response = input("\n是否打开桌面文件夹? (y/n): ")
        if response.lower() == 'y':
            os.startfile(desktop)  # Windows
            # 对于Mac: os.system(f'open "{desktop}"')
            # 对于Linux: os.system(f'xdg-open "{desktop}"')
    else:
        print("\n❌ 题库处理失败，请检查错误信息")

    input("\n按回车键退出...")


if __name__ == "__main__":
    main()