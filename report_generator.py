import pandas as pd
import logging
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


def format_header(worksheet):
    """
    Apply formatting to header row.
    """
    header_fill = PatternFill(
        start_color="1E1E3A",
        end_color="1E1E3A",
        fill_type="solid"
    )

    for cell in worksheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")

    worksheet.freeze_panes = "A2"


def auto_adjust_column_width(worksheet, dataframe):
    """
    Automatically adjust column width based on content.
    """
    for i, column in enumerate(dataframe.columns, 1):
        max_length = max(
            dataframe[column].astype(str).map(len).max(),
            len(column)
        )
        adjusted_width = max_length + 4
        worksheet.column_dimensions[get_column_letter(i)].width = adjusted_width


def write_sheet(writer, sheet_name, dataframe):
    """
    Write dataframe to Excel sheet with formatting.
    """
    dataframe.to_excel(writer, sheet_name=sheet_name, index=False)
    worksheet = writer.book[sheet_name]
    format_header(worksheet)
    auto_adjust_column_width(worksheet, dataframe)


def generate_excel_report(output_path: str, processed_data: dict) -> None:
    """
    Generate formatted Excel report.

    Args:
        output_path (str): Path to save the report.
        processed_data (dict): Processed places data.
    """
    try:
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            write_sheet(writer, "Summary", processed_data["summary"])
            write_sheet(writer, "Places", processed_data["places"])
            write_sheet(writer, "Categories", processed_data["categories"])

        logging.info("Excel report generated successfully.")

    except Exception as e:
        logging.error(f"Error generating report: {e}")
        raise