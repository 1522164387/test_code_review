import pandas as pd
import re


def add_punctuation_if_missing(text):
    """
    检查文本是否以标点符号结尾，如果没有则添加句号
    """
    if pd.isna(text) or text == '':
        return text

    # 定义标点符号的正则表达式（包括中文和英文标点）
    punctuation_pattern = r'[。？！.;!?…]+$'

    # 检查是否以标点符号结尾
    if not re.search(punctuation_pattern, str(text)):
        return str(text) + '。'
    else:
        return text


def process_excel_file(file_path, output_path=None):
    """
    处理Excel文件中的text列
    """
    try:
        # 读取Excel文件
        df = pd.read_excel(file_path)

        # 检查是否存在text列
        if 'text' not in df.columns:
            print("错误：文件中没有找到 'text' 列")
            return None

        # 处理text列
        df['text'] = df['text'].apply(add_punctuation_if_missing)

        # 保存结果
        if output_path:
            df.to_excel(output_path, index=False)
            print(f"处理完成！结果已保存到: {output_path}")
        else:
            # 如果没有指定输出路径，覆盖原文件
            df.to_excel(file_path, index=False)
            print(f"处理完成！原文件已更新: {file_path}")

        # 显示处理前后的对比
        print("\n处理结果示例:")
        print("=" * 50)
        original_df = pd.read_excel(file_path) if output_path else None

        for i, row in df.iterrows():
            print(f"行 {i + 1}:")
            print(f"  处理后: {row['text']}")
            if original_df is not None:
                print(f"  处理前: {original_df.loc[i, 'text']}")
            print("-" * 30)

        return df

    except FileNotFoundError:
        print(f"错误：找不到文件 {file_path}")
        return None
    except Exception as e:
        print(f"处理文件时出现错误: {e}")
        return None


# 主程序
if __name__ == "__main__":
    # 设置文件路径
    input_file = r"D:\work\finetune\finetune_jinav2_bidi_cosent\10.29finetune\dataset\臻心贷v0.2_testA_994条+ood.xlsx"  # 请替换为你的实际文件路径
    output_file = r"D:\work\finetune\finetune_jinav2_bidi_cosent\10.29finetune\dataset\臻心贷v0.2_testA_994条+ood_标点符号.xlsx"  # 输出文件路径

    # 处理文件
    result_df = process_excel_file(input_file, output_file)

    if result_df is not None:
        print(f"\n总共处理了 {len(result_df)} 行数据")