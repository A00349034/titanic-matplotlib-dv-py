"""
Part 2: Network intrusions data set.

Modify the program to visualise the data, as follows. You may assume
that `matplotlib.pyplot` has been imported as `plt`. You may not
import anything else.

(a) Using the object-oriented syntax for matplotlib, create a figure
    and an axes which will contain 8 visualisations in 4 rows and
    2 columns, with dimensions 18" x 30", and display a title for the
    figure.

(b) Create the following visualisations, with appropriate titles and
    labels, and display them in the figure:

    1. A line plot showing the number of network events each minute
       using `events_dict`.

    2. A histogram of the event durations using `duration_list`, using
       appropriate bins (intervals).

    3. A pie chart of the frequencies of the event types using
       `event_type_dict`, displaying the percentage frequencies.

    4. A vertical bar chart of the frequencies of the protocols using
       `protocol_dict`.

    5. Box plots of the Sent Packets and Received Packets, displaying
       the mean lines, using `sPackets_list` and `rPackets_list`,
       respectively.

    6. Violin plots of the Sent Packets and Received Packets,
       displaying the mean lines.

    7. A scatter plot of the Received Packets versus the Sent Packets,
       with marker size 2.

    8. Line plots of the average Sent Packets per minute and Received
       Packets per minute with a legend, using `avg_sPackets_list` and
       `avg_rPackets_list`, respectively.


@author: Mark Crowe

@url: <https://www.github.com/a00349034/titanic-matplotlib-dv-py/>
"""

import os

import matplotlib.pyplot as plt

# events_dict, duration_list, protocol_dict, event_type_dict, s_packets_list,
# r_packets_list, avg_s_packets_list, avg_r_packets_list
NetworkData = tuple[
    dict[str, int],
    list[float],
    dict[str, int],
    dict[str, int],
    list[float],
    list[float],
    list[float],
    list[float],
]


def read_network_events(
    data_file_path: str,
) -> list[tuple[str, str, float, float, float, str]]:
    """
    Read the network data file into a list of its events.

    :param data_file_path: The path of the network data CSV file.
    :return: One (minute, protocol, duration, s_packets, r_packets, event_type)
             tuple for each event. A line that doesn't split into six values
             is reported and skipped.
    """
    events_list = []

    with open(data_file_path, encoding="utf-8") as data_file:
        _ = data_file.readline()  # discard the column headers

        for line in data_file:
            try:
                minute, protocol, duration, s_packets, r_packets, event_type = (
                    line.strip().split(",")
                )
                events_list.append(
                    (
                        minute,
                        protocol,
                        float(duration),
                        float(s_packets),
                        float(r_packets),
                        event_type,
                    )
                )
            except ValueError:
                print(f"Unable to split {line.strip()}, skipping")

    return events_list


def average_by_minute(packets_by_minute_dict: dict[str, list[float]]) -> list[float]:
    """
    Average each minute's packets, in order of minute.

    :param packets_by_minute_dict: The packets of every event, keyed by minute.
    :return: The average packets per event for each minute.
    """
    return [
        sum(packets_by_minute_dict[minute]) / len(packets_by_minute_dict[minute])
        for minute in sorted(packets_by_minute_dict)
    ]


def load_network_data(data_file_path: str) -> NetworkData:
    """
    Read the network data file into the data structures the question names.

    :param data_file_path: The path of the network data CSV file.
    :return: events_dict, duration_list, protocol_dict, event_type_dict,
             s_packets_list, r_packets_list, avg_s_packets_list and
             avg_r_packets_list.
    """
    events_dict = {}
    duration_list = []
    protocol_dict = {}
    event_type_dict = {}
    s_packets_list = []
    r_packets_list = []
    s_packets_by_minute_dict = {}
    r_packets_by_minute_dict = {}

    for minute, protocol, duration, s_packets, r_packets, event_type in (
        read_network_events(data_file_path)
    ):
        events_dict[minute] = events_dict.get(minute, 0) + 1
        duration_list.append(duration)
        s_packets_list.append(s_packets)
        r_packets_list.append(r_packets)
        protocol_dict[protocol] = protocol_dict.get(protocol, 0) + 1
        event_type_dict[event_type] = event_type_dict.get(event_type, 0) + 1
        if minute in s_packets_by_minute_dict:
            s_packets_by_minute_dict[minute].append(s_packets)
        else:
            s_packets_by_minute_dict[minute] = [s_packets]
        if minute in r_packets_by_minute_dict:
            r_packets_by_minute_dict[minute].append(r_packets)
        else:
            r_packets_by_minute_dict[minute] = [r_packets]

    return (
        events_dict,
        duration_list,
        protocol_dict,
        event_type_dict,
        s_packets_list,
        r_packets_list,
        average_by_minute(s_packets_by_minute_dict),
        average_by_minute(r_packets_by_minute_dict),
    )


def build_network_visualisations(network_data: NetworkData) -> plt.Figure:
    """
    Build the 4 x 2 figure of the eight network visualisations.

    :param network_data: The data structures load_network_data returns:
                         events_dict, the number of events each minute;
                         duration_list, the duration of every event, in
                         seconds; protocol_dict and event_type_dict, the
                         number of events for each protocol and each type;
                         s_packets_list and r_packets_list, the packets sent
                         and received in each event; and avg_s_packets_list
                         and avg_r_packets_list, the average packets sent and
                         received per event, each minute.
    :return: The figure, not yet shown or saved.
    """
    (
        events_dict,
        duration_list,
        protocol_dict,
        event_type_dict,
        s_packets_list,
        r_packets_list,
        avg_s_packets_list,
        avg_r_packets_list,
    ) = network_data

    # (a) A figure and axes: 4 rows, 2 columns, 18" x 30", with a title
    fig, axs = plt.subplots(4, 2, figsize=(18, 30))
    _ = fig.suptitle("Network Intrusions Data Set: Events over 10 Minutes", fontsize=20)

    # (b) 1. A line plot of the number of network events each minute
    _ = axs[0, 0].set_title("Number of Events each Minute")
    _ = axs[0, 0].set_xlabel("Minute")
    _ = axs[0, 0].set_ylabel("Number of events")
    axs[0, 0].grid(axis="both")
    _ = axs[0, 0].plot(events_dict.keys(), events_dict.values())

    # (b) 2. A histogram of the event durations, in intervals of 0.05 seconds
    _ = axs[0, 1].set_title("Duration of Events")
    _ = axs[0, 1].set_xlabel("Duration (seconds)")
    _ = axs[0, 1].set_ylabel("Number of events")
    axs[0, 1].grid(axis="y")
    duration_bins = [i / 20 for i in range(0, 11)]
    _ = axs[0, 1].hist(duration_list, duration_bins, edgecolor="black")

    # (b) 3. A pie chart of the event types, with percentages
    _ = axs[1, 0].set_title("Event Types")
    _ = axs[1, 0].pie(
        event_type_dict.values(), labels=event_type_dict.keys(), autopct="%.1f%%"
    )

    # (b) 4. A vertical bar chart of the protocols
    _ = axs[1, 1].set_title("Events by Protocol")
    _ = axs[1, 1].set_xlabel("Protocol")
    _ = axs[1, 1].set_ylabel("Number of events")
    axs[1, 1].grid(axis="y")
    _ = axs[1, 1].bar(protocol_dict.keys(), protocol_dict.values())

    # (b) 5. Box plots of the sent and received packets, with the mean lines
    _ = axs[2, 0].set_title("Box Plots of Sent and Received Packets")
    _ = axs[2, 0].set_ylabel("Number of packets")
    axs[2, 0].grid(axis="y")
    _ = axs[2, 0].boxplot(
        [s_packets_list, r_packets_list],
        tick_labels=["Sent", "Received"],
        showmeans=True,
        meanline=True,
    )

    # (b) 6. Violin plots of the sent and received packets, with the mean lines
    _ = axs[2, 1].set_title("Violin Plots of Sent and Received Packets")
    _ = axs[2, 1].set_ylabel("Number of packets")
    axs[2, 1].grid(axis="y")
    _ = axs[2, 1].violinplot([s_packets_list, r_packets_list], showmeans=True)
    _ = axs[2, 1].set_xticks([1, 2])
    _ = axs[2, 1].set_xticklabels(["Sent", "Received"])

    # (b) 7. A scatter plot of the received packets against the sent packets
    _ = axs[3, 0].set_title("Received Packets against Sent Packets")
    _ = axs[3, 0].set_xlabel("Sent packets")
    _ = axs[3, 0].set_ylabel("Received packets")
    axs[3, 0].grid(axis="both")
    _ = axs[3, 0].scatter(x=s_packets_list, y=r_packets_list, s=2)

    # (b) 8. Line plots of the average sent and received packets each minute
    _ = axs[3, 1].set_title("Average Packets per Event each Minute")
    _ = axs[3, 1].set_xlabel("Minute")
    _ = axs[3, 1].set_ylabel("Average number of packets")
    axs[3, 1].grid(axis="both")
    minutes = sorted(events_dict)
    _ = axs[3, 1].plot(minutes, avg_s_packets_list, label="Sent")
    _ = axs[3, 1].plot(minutes, avg_r_packets_list, label="Received")
    _ = axs[3, 1].legend()
    return fig


def part_two(
    data_file_path: str = "net-data.csv", output_file_path: str = "net_viz.png"
) -> None:
    """
    Load the network data, then save the eight visualisations as a PNG and
    show them.

    :param data_file_path: The network data CSV file to read.
    :param output_file_path: Where to save the PNG. Its folder is made if
                             it isn't there.
    """
    try:
        network_data = load_network_data(data_file_path)
    except FileNotFoundError:
        print(f"Unable to open file {data_file_path}")
        return

    fig = build_network_visualisations(network_data)

    # Save the figure before showing it: at 18" x 30" it's too big for the
    # screen, so it's shrunk to fit its window and would be saved that way
    os.makedirs(os.path.dirname(os.path.abspath(output_file_path)), exist_ok=True)
    fig.savefig(output_file_path)
    plt.show()


def main() -> None:
    """
    Run Part 2 on the data file in the project's assets folder, saving
    the PNG to its figures folder.
    """
    project_directory = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_directory = os.path.join(project_directory, "assets")
    output_directory = os.path.join(project_directory, "figures")
    part_two(
        os.path.join(data_directory, "net-data.csv"),
        os.path.join(output_directory, "net_viz.png"),
    )


if __name__ == "__main__":
    main()
