import pandas as pd


def load_file(file):

    # =====================================
    # GET FILE NAME
    # =====================================

    if isinstance(file, str):

        file_name = file.lower()

    else:

        file_name = file.name.lower()

    # =====================================
    # READ CSV
    # =====================================

    if file_name.endswith(".csv"):

        try:

            df = pd.read_csv(
                file,
                encoding="utf-8"
            )

        except:

            try:

                df = pd.read_csv(
                    file,
                    encoding="cp874"
                )

            except:

                df = pd.read_csv(
                    file,
                    encoding="latin1"
                )

    # =====================================
    # READ XLSX
    # =====================================

    elif file_name.endswith(".xlsx"):

        df = pd.read_excel(
            file,
            engine="openpyxl"
        )

    # =====================================
    # READ XLS
    # =====================================

    elif file_name.endswith(".xls"):

        df = pd.read_excel(
            file,
            engine="xlrd"
        )

    else:

        raise ValueError(
            "Unsupported file format"
        )

    return df